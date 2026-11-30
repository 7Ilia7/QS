"""Two official origins, isolated state, mocked notifications, loopback HTTP only."""
import http.client
import json
import os
from pathlib import Path
import socket
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch
import uuid

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app/backend'))
import server
from server import App, Store, Server, TARGET, configured_origins

OLD='https://quality-service-hair.165-245-223-138.sslip.io'
NEW='https://qshair.com.ua'
REJECTED=['https://www.qshair.com.ua','http://qshair.com.ua',NEW+'/',NEW+':443',NEW+'.evil.example',
          'https://other.example','https://sub.qshair.com.ua','null','',OLD+' '+NEW,NEW+', '+OLD,
          'https://QSHAIR.COM.UA',NEW+'?x=1','https://user@qshair.com.ua','https://*.qshair.com.ua']

def data(kind='callback'):
    item={'request_id':str(uuid.uuid4()),'type':kind,'source':'qc-web','consent':True}
    if kind=='callback':item['phone']='+380000000001'
    else:item['review']='LOCAL MOCK review text'
    return item


class Origins(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.store=Store(self.temp.name)
        self.calls=[]
        def send(item):
            self.calls.append(item)
            return {'ok':True,'result':{'message_id':1,'chat':{'id':int(TARGET)}}}
        self.send=send
        self.app=App(self.store,send,OLD,additional_origin=NEW,per_ip=100,total=100)
        self.block=patch('socket.create_connection',side_effect=AssertionError('external connection forbidden'))
        self.block.start()

    def tearDown(self):
        self.block.stop()
        self.store.close()
        self.temp.cleanup()

    def post(self,item,origin,app=None):
        headers={'Content-Type':'application/json','Idempotency-Key':item['request_id']}
        if origin is not None:headers['Origin']=origin
        return (app or self.app).request('POST','/api/forms',headers,json.dumps(item).encode())

    def test_both_origins_both_types_status_capabilities_and_opaque_responses(self):
        for origin in (OLD,NEW):
            self.assertEqual(self.app.request('GET','/api/forms/capabilities',{'Origin':origin}),(200,{'estimate':{'version':1}}))
            for kind in ('callback','review'):
                item=data(kind)
                code,body=self.post(item,origin)
                self.assertEqual((code,body['status']),(200,'delivered'))
                self.assertEqual(self.app.request('GET','/api/forms/status?request_id='+item['request_id'],{'Origin':origin}),(200,body))
                self.assertNotIn('phone',body);self.assertNotIn('target',body)
                self.assertNotIn('Access-Control-Allow-Origin',body)
        self.assertEqual(len(self.calls),4)

    def test_reject_alias_missing_origin_and_untrusted_get_before_send(self):
        for origin in [None]+REJECTED:
            self.assertEqual(self.post(data(),origin)[0],403,origin)
        for origin in REJECTED:
            for path in ('/api/forms/capabilities','/api/forms/status?request_id='+str(uuid.uuid4())):
                self.assertEqual(self.app.request('GET',path,{'Origin':origin})[0],403)
        self.assertEqual(self.calls,[])
        self.assertEqual(len(self.store.data['records']),0)
        self.assertEqual(self.app.request('GET','/api/forms/capabilities',{})[0],200)

    def test_legacy_single_origin_and_config_only_retirement_and_rollback(self):
        for primary,denied in ((OLD,NEW),(NEW,OLD),('http://127.0.0.1:12345',OLD)):
            app=App(self.store,self.send,primary)
            self.assertEqual(self.post(data(),primary,app)[0],200)
            self.assertEqual(self.post(data(),denied,app)[0],403)
        for primary,extra in ((OLD,NEW),(NEW,OLD)):
            app=App(self.store,self.send,primary,additional_origin=extra)
            self.assertEqual(self.post(data(),primary,app)[0],200)
            self.assertEqual(self.post(data(),extra,app)[0],200)

    def test_bad_transition_config_is_not_silently_ignored(self):
        for extra in REJECTED+[OLD,'http://127.0.0.1:12345']:
            with self.assertRaises(ValueError,msg=repr(extra)):
                configured_origins(OLD,extra)
        with self.assertRaises(ValueError):configured_origins('https://other.example',NEW)

    def test_shared_idempotency_and_estimate_fingerprint_across_origins(self):
        item=data();item['estimate']={'version':1,'master':'olena','grams':99.99999999999999,'removal':True}
        first=self.post(item,OLD)
        self.assertEqual(self.post(item,NEW),first)
        item['estimate']['grams']=100
        self.assertEqual(self.post(item,NEW)[0],409)
        self.assertEqual(len(self.calls),1)
        self.assertNotIn('estimate',first[1])

    def test_cross_origin_unknown_never_retries(self):
        def uncertain(item):
            self.calls.append(item)
            raise TimeoutError('LOCAL MOCK')
        self.app.send=uncertain
        item=data()
        first=self.post(item,OLD)
        self.assertEqual((first[0],first[1]['status'],first[1]['retry_safe']),(503,'unknown',False))
        self.assertEqual(self.post(item,NEW)[0],202)
        self.assertEqual(len(self.calls),1)

    def test_invalid_config_precedes_state_and_credentials_access(self):
        with patch.dict(os.environ,{'QS_ORIGIN':OLD,'QS_ADDITIONAL_ORIGIN':'https://www.qshair.com.ua'},clear=True),patch.object(sys,'argv',['server.py']),patch.object(server,'Store') as store:
            with self.assertRaises(ValueError):server.main()
            store.assert_not_called()

    def test_initialization_keeps_no_origin_or_token_requirement(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.dict(os.environ,{'QS_STATE_DIR':directory},clear=True),patch.object(sys,'argv',['server.py','--initialize-state']),patch.object(server,'Telegram') as transport:
                server.main()
                transport.assert_not_called()
                self.assertTrue((Path(directory)/'outcomes.json').is_file())

    def test_real_loopback_http_matrix_and_no_cors_headers(self):
        self.block.stop()
        original=socket.create_connection
        def local(address,*args,**kwargs):
            if address[0]!='127.0.0.1':raise AssertionError('nonlocal connection forbidden')
            return original(address,*args,**kwargs)
        with patch('socket.create_connection',side_effect=local):
            listener=Server(('127.0.0.1',0),self.app)
            worker=threading.Thread(target=listener.serve_forever,daemon=True);worker.start()
            def call(method,path,origin,item=None):
                connection=http.client.HTTPConnection('127.0.0.1',listener.server_port,timeout=2)
                headers={} if origin is None else {'Origin':origin}
                body=None
                if item:
                    headers.update({'Content-Type':'application/json','Idempotency-Key':item['request_id']});body=json.dumps(item)
                connection.request(method,path,body,headers)
                response=connection.getresponse();status=response.status;headers=dict(response.headers);body=response.read();connection.close()
                self.assertEqual(headers['Cache-Control'],'no-store')
                self.assertFalse(any(k.lower().startswith('access-control-') for k in headers))
                return status,json.loads(body)
            try:
                for origin in (OLD,NEW):
                    self.assertEqual(call('GET','/api/forms/capabilities',origin)[0],200)
                    item=data();code,result=call('POST','/api/forms',origin,item)
                    self.assertEqual(code,200)
                    self.assertEqual(call('GET','/api/forms/status?request_id='+item['request_id'],origin),(200,result))
                for origin in (None,'null','https://www.qshair.com.ua','https://evil.example'):
                    self.assertEqual(call('POST','/api/forms',origin,data())[0],403)
            finally:
                listener.shutdown();listener.server_close();worker.join()
        self.block.start()


if __name__=='__main__':unittest.main(verbosity=2)
