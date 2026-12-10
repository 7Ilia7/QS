"""Loopback allowlist-only exact static preview, with no provider transports."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import unquote,urlsplit
import argparse,base64,hashlib,json,re,os
ROOT=Path(__file__).resolve().parents[3]
def main():
 p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8093);p.add_argument('--site',type=Path,default=ROOT/'site');p.add_argument('--allowlist',type=Path,default=ROOT/'release/allowlist.json');a=p.parse_args()
 site=a.site.resolve();public=set(json.loads(a.allowlist.read_text())['public'])
 inline=re.findall(r'<script type="application/ld\+json">(.*?)</script>',(site/'index.html').read_text(),re.S)
 hashes=' '.join("'sha256-"+base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()+"'" for s in inline)
 class Handler(SimpleHTTPRequestHandler):
  def __init__(self,*args,**kw):super().__init__(*args,directory=str(site),**kw)
  def allowed(self):return (unquote(urlsplit(self.path).path).lstrip('/') or 'index.html') in public
  def do_GET(self):
   if not self.allowed():self.send_error(404);return
   super().do_GET()
  def do_HEAD(self):
   if not self.allowed():self.send_error(404);return
   super().do_HEAD()
  def do_POST(self):self.send_error(405,'Static preview: forms disabled')
  def end_headers(self):
   self.send_header('Cache-Control','no-store');self.send_header('X-QS-Local-Preview','static-no-outbound')
   self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self' "+hashes+"; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; connect-src 'none'; frame-src 'none'; form-action 'none'; object-src 'none'; base-uri 'self'");super().end_headers()
  def log_message(self,*args):pass
 print(json.dumps({'pid':os.getpid(),'port':a.port,'site':str(site),'mode':'STATIC-NO-OUTBOUND'}),flush=True)
 ThreadingHTTPServer(('127.0.0.1',a.port),Handler).serve_forever()
if __name__=='__main__':main()
