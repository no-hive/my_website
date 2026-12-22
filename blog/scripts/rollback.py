#!/usr/bin/env python3
"""Move IPNS to an existing verified CID after explicit manual confirmation."""
import json
import os
from pathlib import Path
import sys
from publish import CID_RE, GATEWAY, call, ipns_identity, required, resolve, retry, rpc

def main():
    target=required('ROLLBACK_CID'); expected=required('EXPECTED_CURRENT_CID')
    if not CID_RE.fullmatch(target) or not CID_RE.fullmatch(expected): raise RuntimeError('Invalid CID')
    if required('CONFIRM_ROLLBACK') != 'ROLLBACK': raise RuntimeError('Type ROLLBACK to confirm')
    token=required('FILEBASE_RPC_TOKEN');key=required('FILEBASE_IPNS_KEY');name=required('FILEBASE_IPNS_NAME')
    if resolve(token,name)!=expected: raise RuntimeError('IPNS no longer points to the expected current CID')
    keys=rpc('key/list',token).get('Keys',[])
    if not any(k.get('Name')==key and ipns_identity(k.get('Id',''))==ipns_identity(name) for k in keys): raise RuntimeError('IPNS key does not match configured name')
    retry(lambda: call(f'{GATEWAY}/ipfs/{target}/index.html'))
    # This check cannot guarantee future availability: keep target pinned separately.
    print('Rolling IPNS back:',expected,'→',target,flush=True)
    rpc('name/publish',token,arg='/ipfs/'+target,key=key)
    Path('rollback-report.json').write_text(json.dumps({'previousCid':expected,'targetCid':target,'ipns':name},indent=2)+'\n')
    retry(lambda: None if resolve(token,name)==target else (_ for _ in ()).throw(RuntimeError('Waiting for IPNS')),attempts=9)
    print('IPNS resolves to',target)

if __name__=='__main__':
    try: main()
    except Exception as e: print('Rollback failed or confirmation is uncertain:',e,file=sys.stderr);sys.exit(1)
