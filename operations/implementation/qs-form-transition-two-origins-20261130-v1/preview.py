"""Two LOCAL mock previews; no credentials, production requests or provider."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import signal
import socket
import sys
import tempfile
import threading

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'app/backend'))
from server import App, Store, Server, TARGET
OLD='https://quality-service-hair.165-245-223-138.sslip.io'
NEW='https://qshair.com.ua'
spec=importlib.util.spec_from_file_location('inherited_preview',ROOT/'operations/implementation/screenshot-fixes-20261105-v1/preview.py')
inherited=importlib.util.module_from_spec(spec);spec.loader.exec_module(inherited)


class LocalOriginAdapter:
    """Only the preview's own localhost Origin is mapped; production App is strict."""
    def __init__(self,app,official):
        self.app,self.official,self.port=app,official,None

    def request(self,method,path,headers,body=b'',peer='127.0.0.1',remaining=None):
        headers={k.lower():v for k,v in headers.items()}
        if headers.get('origin')==f'http://127.0.0.1:{self.port}':
            headers['origin']=self.official
        return self.app.request(method,path,headers,body,peer,remaining)


def handler(public):
    class Preview(inherited.make_handler(public)):
        def do_GET(self):
            if self.path.split('?')[0] in ('/','/__local_demo'):
                origin=self.server.app.official
                other=next(s for s in self.server.peers if s is not self.server)
                text=f'''<!doctype html><html lang="uk"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>QS LOCAL DEMO — два адреси</title><style>body{{margin:0;background:#17120c;color:#ffe3a0;font:15px system-ui}}header{{padding:10px}}a{{color:#ffe3a0}}iframe{{display:block;border:0;width:100%;height:calc(100dvh - 120px)}}</style><header><strong>LOCAL MOCK — справжні заявки НЕ надсилаються. Telegram вимкнено.</strong><br>Симуляція Origin: {origin}. Локальний адаптер, без перевірки DNS/TLS.<br><a href="http://127.0.0.1:{other.server_port}/__local_demo">Переглянути інший адрес</a>. Лише synthetic дані; успіх означає локальну імітацію.</header><iframe title="QS локальна форма" src="/index.html" sandbox="allow-scripts allow-same-origin allow-forms"></iframe></html>'''.encode()
                self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8')
                self.send_header('Content-Length',str(len(text)));self.send_header('Cache-Control','no-store')
                self.send_header('Connection','close');self.end_headers();self.wfile.write(text)
                self.close_connection=True
            else:super().do_GET()
    return Preview


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--old-port',type=int,default=0)
    parser.add_argument('--new-port',type=int,default=0)
    args=parser.parse_args()
    socket.create_connection=lambda *a,**k: (_ for _ in ()).throw(RuntimeError('preview external network forbidden'))
    public=set(json.loads((ROOT/'release/allowlist.json').read_text())['public'])
    def mock_sender(data):
        return {'ok':True,'result':{'message_id':1,'chat':{'id':int(TARGET)}}}
    with tempfile.TemporaryDirectory(prefix='qs-two-origins-demo-') as state:
        store=Store(state)
        app=App(store,mock_sender,OLD,additional_origin=NEW)
        listeners=[]
        try:
            for origin,port in ((OLD,args.old_port),(NEW,args.new_port)):
                adapter=LocalOriginAdapter(app,origin)
                listener=Server(('127.0.0.1',port),adapter)
                adapter.port=listener.server_port
                listener.RequestHandlerClass=handler(public)
                listeners.append(listener)
            for listener in listeners:listener.peers=listeners
            for listener in listeners:
                threading.Thread(target=listener.serve_forever,daemon=True).start()
            info={'pid':os.getpid(),'mode':'LOCAL-MOCK-NO-DELIVERY','public_root':str(ROOT/'site'),
                  'origins':[{'simulated_origin':s.app.official,'port':s.server_port,'url':f'http://127.0.0.1:{s.server_port}/__local_demo'} for s in listeners]}
            (ROOT.parent/'preview-runtime.json').write_text(json.dumps(info,indent=2)+'\n')
            print(json.dumps(info),flush=True)
            stopped=threading.Event()
            signal.signal(signal.SIGTERM,lambda *_:stopped.set())
            signal.signal(signal.SIGINT,lambda *_:stopped.set())
            stopped.wait()
        finally:
            for listener in listeners:listener.shutdown();listener.server_close()
            store.close()


if __name__=='__main__':main()
