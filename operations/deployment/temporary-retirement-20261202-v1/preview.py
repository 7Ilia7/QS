"""Supervised native Caddy + GET-only existing App, all loopback, no credentials."""
from pathlib import Path
import argparse,json,os,re,signal,subprocess,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
TEMP='quality-service-hair.165-245-223-138.sslip.io'
def main():
    p=argparse.ArgumentParser();p.add_argument('--caddy',type=Path,required=True);p.add_argument('--runtime',type=Path,required=True);p.add_argument('--prepare-only',action='store_true');a=p.parse_args()
    rt=a.runtime.resolve();assert rt!=ROOT and ROOT not in rt.parents;rt.mkdir(parents=True,exist_ok=True)
    env=dict(os.environ)
    for key,name in [('XDG_CONFIG_HOME','config'),('XDG_DATA_HOME','data'),('TMPDIR','tmp')]:
        (rt/name).mkdir(exist_ok=True);env[key]=str(rt/name)
    for secret in ['QS_TELEGRAM_TOKEN','QS_TELEGRAM_CHAT_ID','QS_STATE_DIR','QS_ORIGIN','QS_ADDITIONAL_ORIGIN']:env.pop(secret,None)
    inner=(HERE/'candidate-QS.Caddyfile').read_text()
    for marker,host in [('qshair.com.ua','qshair.com.ua'),('http://'+TEMP+', https://'+TEMP,TEMP),('www.qshair.com.ua','www.qshair.com.ua')]:
        inner,count=re.subn(r'(?m)^'+re.escape(marker)+r' \{$',f'http://{host}:8078 {{\n    bind 127.0.0.1',inner)
        assert count==1
    assert inner.count('reverse_proxy 127.0.0.1:8787 {')==1
    inner=inner.replace('reverse_proxy 127.0.0.1:8787 {','reverse_proxy 127.0.0.1:8079 {',1).replace('root * /srv/hair-sites/qc/current',f'root * "{ROOT / "site"}"')
    overlay=rt/'overlay';overlay.mkdir(exist_ok=True)
    config={'schema':2,'mode':'local_preview','origin':'http://127.0.0.1:8076','preview':True,'measurement':{'enabled':False,'ga4_id':None,'enhanced_measurement_disabled':True,'ads_import_approved':False}}
    (overlay/'site-config.js').write_text('window.QS_SITE_CONFIG = '+json.dumps(config)+';\n')
    csp="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; connect-src 'none'; frame-src 'none'; form-action 'none'; base-uri 'self'; object-src 'none'"
    fronts=[]
    for port,host in [(8076,'qshair.com.ua'),(8077,TEMP)]:
        extra=''
        other_api='    handle /api/* {\n        respond "Local preview: other API paths disabled" 403\n    }\n' if port==8076 else ''
        if port==8076:
            extra=f'''    handle /site-config.js {{
        root * "{overlay}"
        file_server
    }}
    handle /__owner {{
        root * "{rt / 'owner'}"
        rewrite * /index.html
        file_server
    }}
'''
        fronts.append(f'''http://127.0.0.1:{port} {{
    bind 127.0.0.1
    header {{
        Content-Security-Policy "{csp}"
        Cache-Control "no-store"
        X-QS-Preview "LOCAL represented-host={host}; read-only-no-metrics-no-provider"
    }}
    @unsafe not method GET HEAD
    handle @unsafe {{
        respond "Local preview: writes disabled" 403
    }}
{extra}    handle /api/forms/capabilities {{
        reverse_proxy 127.0.0.1:8078 {{
            header_up Host {host}
        }}
    }}
{other_api}    handle {{
        reverse_proxy 127.0.0.1:8078 {{
            header_up Host {host}
        }}
    }}
}}
''')
    conf=rt/'Caddyfile';conf.write_text('{\n    admin off\n    auto_https off\n}\n'+inner+'\n'+'\n'.join(fronts))
    for action in ['adapt','validate']:
        r=subprocess.run([str(a.caddy),action,'--config',str(conf),'--adapter','caddyfile'],env=env,capture_output=True,text=True)
        (rt/(action+'.stdout')).write_text(r.stdout);(rt/(action+'.stderr')).write_text(r.stderr);r.check_returncode()
    if a.prepare_only:return
    children=[]
    def stop(*_):
        for child in reversed(children):
            if child.poll() is None:child.terminate()
        raise SystemExit(0)
    signal.signal(signal.SIGTERM,stop);signal.signal(signal.SIGINT,stop)
    try:
        for name,cmd in [('readonly_backend',[sys.executable,'-B',str(HERE/'readonly_backend.py'),'--port','8079']),('caddy',[str(a.caddy),'run','--config',str(conf),'--adapter','caddyfile'])]:
            log=(rt/(name+'.log')).open('ab');child=subprocess.Popen(cmd,env=env,stdout=log,stderr=log);log.close();children.append(child)
        (rt/'processes.json').write_text(json.dumps({'supervisor':os.getpid(),'backend':children[0].pid,'caddy':children[1].pid,'ports':[8076,8077,8078,8079]},indent=2)+'\n')
        while all(x.poll() is None for x in children):
            try:children[-1].wait(timeout=.5)
            except subprocess.TimeoutExpired:pass
    finally:
        for child in reversed(children):
            if child.poll() is None:child.terminate()
            try:child.wait(timeout=5)
            except subprocess.TimeoutExpired:child.kill();child.wait()
if __name__=='__main__':main()
