"""Real automatic HTTP routing with certificate management disabled, no keys."""
from pathlib import Path
import argparse,json,os,subprocess,time,urllib.request,urllib.error
from urllib.parse import urlsplit
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
TEMP='quality-service-hair.165-245-223-138.sslip.io'
p=argparse.ArgumentParser();p.add_argument('--caddy',type=Path,required=True);p.add_argument('--runtime',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();rt=a.runtime;rt.mkdir(parents=True,exist_ok=True)
env=dict(os.environ)
for key,name in [('XDG_CONFIG_HOME','config'),('XDG_DATA_HOME','data'),('TMPDIR','tmp')]:
    (rt/name).mkdir(exist_ok=True);env[key]=str(rt/name)
candidate=(HERE/'candidate-QS.Caddyfile').read_text()
for marker in ['qshair.com.ua {',f'http://{TEMP}, https://{TEMP} {{','www.qshair.com.ua {']:
    assert sum(line==marker for line in candidate.splitlines())==1
    # Exact whole lines, preserving both explicit old-host schemes.
    candidate='\n'.join(line+'\n    bind 127.0.0.1' if line==marker else line for line in candidate.split('\n'))
candidate=candidate.replace('root * /srv/hair-sites/qc/current',f'root * "{ROOT / "site"}"').replace('reverse_proxy 127.0.0.1:8787 {','reverse_proxy 127.0.0.1:8079 {')
conf=rt/'Caddyfile';conf.write_text('{\n    admin off\n    http_port 8080\n    https_port 8081\n    auto_https disable_certs\n}\n'+candidate)
adapt=subprocess.run([str(a.caddy),'adapt','--config',str(conf),'--adapter','caddyfile'],env=env,capture_output=True,text=True,check=True);(rt/'adapt.json').write_text(adapt.stdout)
prod=subprocess.run([str(a.caddy),'adapt','--config',str(HERE/'candidate-QS.Caddyfile'),'--adapter','caddyfile'],capture_output=True,text=True,check=True);(rt/'production-adapt.json').write_text(prod.stdout)
servers=json.loads(prod.stdout)['apps']['http']['servers'];routes=[]
def has_gone(x):
    if isinstance(x,dict):return x.get('handler')=='static_response' and x.get('status_code')==410 or any(has_gone(v) for v in x.values())
    return isinstance(x,list) and any(has_gone(v) for v in x)
for s in servers.values():
    for route in s.get('routes',[]):
        if any(m.get('host')==[TEMP] for m in route.get('match',[])) and has_gone(route):routes.append(s['listen'])
assert sorted(routes)==[[':443'],[':80']],routes
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect());log=(rt/'run.log').open('wb');child=subprocess.Popen([str(a.caddy),'run','--config',str(conf),'--adapter','caddyfile'],env=env,stdout=log,stderr=log);rows=[]
try:
    import socket
    for _ in range(50):
        try:
            with socket.create_connection(('127.0.0.1',8080),timeout=.1):pass
            break
        except OSError:
            assert child.poll() is None;time.sleep(.05)
    for host in [TEMP,'qshair.com.ua','www.qshair.com.ua']:
        for path in ['/','/home?x=1&x=2&a=%2F','/robots.txt','/api/forms/capabilities']:
            req=urllib.request.Request('http://127.0.0.1:8080'+path,headers={'Host':host})
            try:r=opener.open(req,timeout=5)
            except urllib.error.HTTPError as e:r=e
            with r:code=r.status;location=r.headers.get('Location');tag=r.headers.get('X-Robots-Tag');body=r.read()
            if host==TEMP:assert code==410 and location is None and tag=='noindex' and body==b'410 Gone'
            else:
                u=urlsplit(location or '');assert code==308 and u.scheme=='https' and u.hostname==host and u.path==urlsplit(path).path and u.query==urlsplit(path).query
            rows.append({'host':host,'path':path,'HTTP':code,'Location':location,'X-Robots-Tag':tag,'PASS':True})
finally:
    child.terminate();child.wait(timeout=5);log.close()
output={'result':'PASS','checks':rows,'passed':len(rows),'production_exact_old_host_410_listeners':routes,'actual_HTTP_router':'loopback8080 with automatic HTTPS redirects ENABLED; certificate management disabled only','HTTPS_handshake':'NOT RUN; production443 route adapted and owner view uses equivalent loopback native handler','keys_certificates_created':False,'provider_or_POST_actions':0,'owned_proof_process_closed':True}
a.output.write_text(json.dumps(output,indent=2)+'\n');print(json.dumps({'result':'PASS','actual_HTTP_checks':len(rows),'both_production_listener_routes':routes}))
