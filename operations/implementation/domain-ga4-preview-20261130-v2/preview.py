"""Owner-only localhost transport. Production public files remain byte-exact.

/release/* is the exact candidate; /owner/* differs ONLY in generated runtime
configuration (loopback local_preview mode). The shipped adapter has a strictly
loopback-only inert sink for that mode. Real Google code is never requested.
The unchanged latest backend runs in disposable state with a mock sender.
"""
import argparse,importlib.util,json,os,signal,socket,sys,tempfile,urllib.parse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('qs_base_preview',ROOT/'operations/implementation/screenshot-fixes-20261105-v1/preview.py')
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)

WRAPPER='''<!doctype html><html lang="uk"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>QS — безпечний локальний перегляд кандидата</title><style>body{margin:0;background:#171714;color:#f1eee7;font:13px Arial;height:100dvh;display:grid;grid-template-rows:auto minmax(0,1fr) auto}header{padding:12px 18px;border-bottom:1px solid #756344}strong{color:#d3b785}iframe{display:block;width:100%;height:100%;min-height:0;border:0}details{padding:8px 18px;max-height:25dvh;overflow:auto}pre{white-space:pre-wrap;overflow-wrap:anywhere}a{color:#d3b785}</style><header><strong>ЛОКАЛЬНИЙ MOCK: Google та Telegram нічого не отримують.</strong><br>Форма і події тут — лише демонстрація. Вводьте тільки вигадані тестові дані. Production-кандидат не опублікований.<br>У демонстрації змінено лише runtime-конфігурацію. <a href="/release/index.html" target="_blank" rel="noopener">Точні production-файли</a></header><iframe id="preview" title="QS — локальна демонстрація банера і форми" src="/owner/index.html" sandbox="allow-scripts allow-same-origin allow-forms"></iframe><details><summary>Локальні анонімні події — без відправки</summary><pre id="events">[]</pre></details><script src="/__preview-ui.js" defer></script></html>'''.encode()

def make_handler(public,origin):
    class OwnerHandler(base.make_handler(public)):
        def log_message(self,*_):pass
        def respond_local(self,body,kind):
            self.send_response(200);self.send_header('Content-Type',kind);self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(body)
        def do_GET(self):
            parsed=urllib.parse.urlsplit(self.path);path=parsed.path
            if path in ['/','/__owner','/__local_demo']:
                return self.respond_local(WRAPPER,'text/html; charset=utf-8')
            if path=='/__preview-ui.js':return self.respond_local((HERE/'preview-ui.js').read_bytes(),'text/javascript; charset=utf-8')
            for prefix in ['/owner/','/release/']:
                if path.startswith(prefix):
                    name=urllib.parse.unquote(path[len(prefix):])
                    if name not in public:self.send_error(404);return
                    if prefix=='/owner/' and name=='site-config.js':
                        c=json.loads((ROOT/'site/site-config.js').read_text().split(' = ',1)[1].strip().rstrip(';'))
                        c.update(mode='local_preview',origin=origin,preview=True)
                        body=('/* LOCAL PREVIEW DERIVATIVE ONLY; not a production payload member. */\nwindow.QS_SITE_CONFIG = '+json.dumps(c,separators=(',',':'))+';\n').encode()
                        return self.respond_local(body,'text/javascript; charset=utf-8')
                    original=self.path;self.path='/'+name+('?' + parsed.query if parsed.query else '')
                    try:return super().do_GET()
                    finally:self.path=original
            return super().do_GET()
    return OwnerHandler

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--port',type=int,default=8068);args=parser.parse_args()
    origin=f'http://127.0.0.1:{args.port}'
    public=set(json.loads((ROOT/'release/allowlist.json').read_text())['public'])
    def mock_send(_):return {'ok':True,'result':{'message_id':1,'chat':{'id':int(base.TARGET)}}}
    socket.create_connection=lambda *a,**k:(_ for _ in ()).throw(RuntimeError('owner preview external connection forbidden'))
    with tempfile.TemporaryDirectory(prefix='qs-domain-owner-mock-') as state:
        store=base.Store(state);app=base.App(store,mock_send,origin);server=base.Server(('127.0.0.1',args.port),app)
        server.RequestHandlerClass=make_handler(public,origin)
        signal.signal(signal.SIGTERM,lambda *_:(_ for _ in ()).throw(KeyboardInterrupt()))
        print(json.dumps({'pid':os.getpid(),'port':args.port,'mode':'LOCAL-MOCK-NO-GOOGLE-NO-DELIVERY','url':origin+'/__owner'}),flush=True)
        try:server.serve_forever()
        except KeyboardInterrupt:pass
        finally:server.server_close();store.close()
if __name__=='__main__':main()
