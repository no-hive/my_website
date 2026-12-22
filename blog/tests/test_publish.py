import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('publisher',ROOT/'blog/scripts/publish.py')
publisher=importlib.util.module_from_spec(spec);spec.loader.exec_module(publisher)
CID='b'+'a'*50
OLD='b'+'b'*50
SHA='a'*40
ENV={'FILEBASE_BUCKET':'test-bucket','FILEBASE_RPC_TOKEN':'secret','FILEBASE_IPNS_KEY':'site','FILEBASE_IPNS_NAME':'k51abc','AWS_ACCESS_KEY_ID':'test','AWS_SECRET_ACCESS_KEY':'secret','RELEASE_TAG':'v1.0.0','RELEASE_SHA':SHA}

class PublishTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);self.root=Path(tmp.name)
        (self.root/'dist').mkdir();(self.root/'dist/index.html').write_text('ok');(self.root/'site.car').write_bytes(b'car')
        self.old_root=publisher.ROOT;self.old_dist=publisher.DIST
        publisher.ROOT=self.root;publisher.DIST=self.root/'dist'
        self.addCleanup(setattr,publisher,'ROOT',self.old_root);self.addCleanup(setattr,publisher,'DIST',self.old_dist)
    def exercise(self,bad_content=False):
        calls=[];resolved=[OLD,OLD,CID]
        def rpc(method,token,**kwargs):
            calls.append(method)
            if method=='key/list': return {'Keys':[{'Name':'site','Id':'k51abc'}]}
            if method=='name/resolve': return {'Path':'/ipfs/'+resolved.pop(0)}
            if method=='name/publish': return {'Name':'k51abc','Value':'/ipfs/'+CID}
            raise AssertionError(method)
        def check_output(args,**kwargs):
            if 'roots' in args:return CID+'\n'
            if 'head-object' in args:return json.dumps({'Metadata':{'cid':CID}})
            if 'rev-parse' in args:return SHA+'\n'
            raise AssertionError(args)
        with patch.dict(os.environ,ENV,clear=True), patch.object(publisher,'rpc',side_effect=rpc), patch.object(publisher,'ipns_identity',return_value=b'key'), patch.object(publisher.subprocess,'run'),patch.object(publisher.subprocess,'check_output',side_effect=check_output),patch.object(publisher,'verify_content',side_effect=RuntimeError('Bad CID') if bad_content else None):
            if bad_content:
                with self.assertRaisesRegex(RuntimeError,'Bad CID'):publisher.run()
            else: publisher.run()
        return calls
    def test_failed_verification_never_updates_ipns(self):
        self.assertNotIn('name/publish',self.exercise(True))
    def test_success_updates_ipns_after_verification(self):
        calls=self.exercise();self.assertEqual(calls.count('name/publish'),1)
        self.assertTrue((self.root/'deployment-report.json').exists())

if __name__=='__main__': unittest.main()
