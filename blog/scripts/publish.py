#!/usr/bin/env python3
"""Filebase release publisher. The IPNS pointer moves only after CID checks pass."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / 'dist'
RPC = 'https://rpc.filebase.io/api/v0/'
GATEWAY = 'https://ipfs.filebase.io'
CID_RE = re.compile(r'^(?:b[a-z2-7]{20,}|Qm[1-9A-HJ-NP-Za-km-z]{44})$')
NAME_RE = re.compile(r'^[a-zA-Z0-9._-]{1,200}$')

def required(key):
    value=os.environ.get(key,'').strip()
    if not value: raise RuntimeError('Missing required configuration: '+key)
    return value

def call(url, *, post=False, token=None):
    headers={'User-Agent':'no-hive-publisher/1'}
    if token: headers['Authorization']='Bearer '+token
    req=Request(url, data=b'' if post else None, headers=headers, method='POST' if post else 'GET')
    with urlopen(req, timeout=45) as response: return response.read()

def retry(fn, attempts=8):
    for i in range(attempts):
        try: return fn()
        except Exception:
            if i+1==attempts: raise
            time.sleep(min(2**i,20))

def rpc(method, token, **params):
    return json.loads(call(RPC+method+'?'+urlencode(params),post=True,token=token))

def ipns_identity(value):
    # Normalize libp2p-key CIDv1 (base36) and legacy base58btc PeerID forms.
    alphabet='123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
    if value.startswith('k'):
        raw=int(value[1:],36); data=raw.to_bytes((raw.bit_length()+7)//8,'big')
        if data[:2] != bytes([1,0x72]): raise ValueError('Unsupported IPNS CID')
        return data[2:]
    if value.startswith('12D3') or value.startswith('Qm'):
        raw=0
        for ch in value: raw=raw*58+alphabet.index(ch)
        return raw.to_bytes((raw.bit_length()+7)//8,'big')
    raise ValueError('Unsupported IPNS name format')

def resolve(token,name):
    result=rpc('name/resolve',token,arg='/ipns/'+name,nocache='true')
    value=result.get('Path','')
    if not value.startswith('/ipfs/') or not CID_RE.fullmatch(value[6:]):
        raise RuntimeError('IPNS did not resolve to an IPFS root CID')
    return value[6:]

def verify_content(cid, paths):
    for path in paths:
        expected=(DIST/path).read_bytes()
        actual=retry(lambda:call(f'{GATEWAY}/ipfs/{cid}/'+quote(path,safe='/')))
        if hashlib.sha256(actual).digest()!=hashlib.sha256(expected).digest():
            raise RuntimeError('Retrieved bytes do not match build: '+path)
        print('Verified:',path)

def run():
    bucket=required('FILEBASE_BUCKET'); token=required('FILEBASE_RPC_TOKEN')
    key=required('FILEBASE_IPNS_KEY'); name=required('FILEBASE_IPNS_NAME')
    required('AWS_ACCESS_KEY_ID');required('AWS_SECRET_ACCESS_KEY')
    if not NAME_RE.fullmatch(bucket) or not NAME_RE.fullmatch(key) or not re.fullmatch(r'[a-zA-Z0-9]+',name): raise RuntimeError('Invalid bucket, key or IPNS name')
    car=ROOT/'site.car'
    if not car.is_file() or not (DIST/'index.html').is_file(): raise RuntimeError('Build and CAR must exist first')
    roots=subprocess.check_output(['npx','--no-install','ipfs-car','roots',str(car)],text=True).strip().splitlines()
    if len(roots)!=1 or not CID_RE.fullmatch(roots[0].strip()): raise RuntimeError('CAR must contain exactly one root CID')
    cid=roots[0].strip(); previous=resolve(token,name)
    tag=required('RELEASE_TAG'); sha=required('RELEASE_SHA')
    object_key=f'releases/{quote(tag,safe="-._")}-{sha[:12]}.car'
    print('Previous CID:',previous,'New CID:',cid,'Release:',tag,'Commit:',sha,flush=True)
    subprocess.run(['aws','--endpoint-url','https://s3.filebase.com','s3','cp',str(car),f's3://{bucket}/{object_key}','--metadata','import=car','--no-progress'],check=True)
    head=subprocess.check_output(['aws','--endpoint-url','https://s3.filebase.com','s3api','head-object','--bucket',bucket,'--key',object_key],text=True)
    metadata={k.lower():v for k,v in json.loads(head).get('Metadata',{}).items()}
    server_cid=metadata.get('cid')
    if server_cid != cid: raise RuntimeError(f'Filebase returned unexpected root CID: {server_cid}')
    candidates=['index.html','blog/index.html','sitemap.xml','llms.txt']
    candidates += [str(p.relative_to(DIST)) for p in sorted((DIST/'blog').glob('*/article.md'))]
    candidates += [str(p.relative_to(DIST)) for p in sorted((DIST/'blog').glob('*/index.html'))]
    verify_content(cid,candidates)
    # Verify the key being used is the expected public name before moving the pointer.
    keys=rpc('key/list',token).get('Keys',[])
    matches=[k for k in keys if k.get('Name')==key and ipns_identity(k.get('Id',''))==ipns_identity(name)]
    if len(matches)!=1: raise RuntimeError('IPNS key does not match configured name; refusing publication')
    # Validate the Git ref again immediately before changing IPNS.
    subprocess.run(['git','fetch','--no-tags','origin','main'],check=True)
    head_sha=subprocess.check_output(['git','rev-parse','FETCH_HEAD'],text=True).strip()
    if head_sha != sha: raise RuntimeError('main has moved since this release; refusing stale publication')
    if resolve(token,name)!=previous: raise RuntimeError('IPNS changed during verification; refusing to overwrite it')
    report={'release':tag,'commit':sha,'previousCid':previous,'newCid':cid,'ipns':name,'status':'update_requested'}
    (ROOT/'deployment-report.json').write_text(json.dumps(report,indent=2)+'\n')
    result=rpc('name/publish',token,arg='/ipfs/'+cid,key=key)
    print('IPNS publish response:',json.dumps(result),flush=True)
    report['status']='publish_returned'
    (ROOT/'deployment-report.json').write_text(json.dumps(report,indent=2)+'\n')
    try:
        retry(lambda: None if resolve(token,name)==cid else (_ for _ in ()).throw(RuntimeError('IPNS has not resolved to new CID')),attempts=9)
    except Exception as exc:
        raise RuntimeError('IPNS update was requested but post-publish resolution failed; verify current name before retry or rollback. '+str(exc)) from exc
    report['status']='verified'
    (ROOT/'deployment-report.json').write_text(json.dumps(report,indent=2)+'\n')
    print('IPNS now resolves to',cid)
    print('Public domain propagation is not verified; test no-hive.gwei.limo after domain setup.')

if __name__=='__main__':
    try: run()
    except Exception as e: print('Publish failed:',e,file=sys.stderr);sys.exit(1)
