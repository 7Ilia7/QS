"""Existing App/GET origin gate, no ledger, no credentials, no sender, loopback."""
from pathlib import Path
import argparse,json,sys,urllib.parse
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'app/backend'))
from server import App,Server,Handler
from service_plan import effective_environment,APEX,OLD
class NoStore:
    def __getattr__(self,key):raise AssertionError('No state available')
def no_send(_):raise AssertionError('Provider disabled')
class ReadOnlyHandler(Handler):
    def denied(self):
        self.send_response(405);self.send_header('Content-Length','0');self.end_headers();self.close_connection=True
    def do_POST(self):self.denied()
    def do_GET(self):
        if self.path!='/api/forms/capabilities':self.denied();return
        super().do_GET()
p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8079);a=p.parse_args()
env=effective_environment({'QS_ORIGIN':OLD,'QS_ADDITIONAL_ORIGIN':APEX})
app=App(NoStore(),no_send,env['QS_ORIGIN'],additional_origin=env.get('QS_ADDITIONAL_ORIGIN'))
server=Server(('127.0.0.1',a.port),app);server.RequestHandlerClass=ReadOnlyHandler
try:server.serve_forever()
finally:server.server_close()
