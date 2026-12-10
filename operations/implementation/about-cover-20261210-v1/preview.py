"""Exact static public files on loopback. No backend, analytics or form transport."""
import argparse,base64,hashlib,json,os,re,signal
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote,urlsplit

ROOT=Path(__file__).resolve().parents[3]
def main():
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8091);a=p.parse_args()
    public=set(json.loads((ROOT/'release/allowlist.json').read_text())['public'])
    inline=re.findall(r'<script type="application/ld\+json">(.*?)</script>',(ROOT/'site/index.html').read_text(),re.S)
    hashes=' '.join("'sha256-"+base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()+"'" for s in inline)
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT/'site'),**kwargs)
        def log_message(self,*_):pass
        def end_headers(self):
            self.send_header('Cache-Control','no-store')
            self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self' "+hashes+"; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; connect-src 'none'; frame-src 'none'; form-action 'none'; object-src 'none'; base-uri 'self'")
            self.send_header('X-QS-Local-Preview','static-no-forms-no-analytics')
            super().end_headers()
        def allowed(self):
            path=unquote(urlsplit(self.path).path).lstrip('/') or 'index.html'
            return path in public
        def do_GET(self):
            if not self.allowed():self.send_error(404);return
            super().do_GET()
        def do_HEAD(self):
            if not self.allowed():self.send_error(404);return
            super().do_HEAD()
        def do_POST(self):self.send_error(405,'Static preview: forms disabled')
    server=ThreadingHTTPServer(('127.0.0.1',a.port),Handler)
    signal.signal(signal.SIGTERM,lambda *_:(_ for _ in ()).throw(KeyboardInterrupt()))
    print(json.dumps({'pid':os.getpid(),'port':a.port,'url':f'http://127.0.0.1:{a.port}/#about','mode':'STATIC-NO-FORMS-NO-ANALYTICS'}),flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
if __name__=='__main__':main()
