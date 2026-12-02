"""Two safe loopback views through the exact native Caddy temporary-host rule."""
import argparse,json,os,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
TEMP='quality-service-hair.165-245-223-138.sslip.io'

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--caddy',type=Path,required=True)
    ap.add_argument('--runtime',type=Path,required=True)
    ap.add_argument('--apex-port',type=int,default=8073)
    ap.add_argument('--temporary-port',type=int,default=8074)
    ap.add_argument('--internal-port',type=int,default=8075)
    ap.add_argument('--prepare-only',action='store_true')
    a=ap.parse_args();rt=a.runtime.resolve()
    assert len({a.apex_port,a.temporary_port,a.internal_port})==3
    assert all(1024<=x<=65535 for x in [a.apex_port,a.temporary_port,a.internal_port])
    assert rt!=ROOT and ROOT not in rt.parents
    rt.mkdir(parents=True,exist_ok=True);env=dict(os.environ)
    for name,child in [('XDG_CONFIG_HOME','config'),('XDG_DATA_HOME','data'),('TMPDIR','tmp')]:
        (rt/child).mkdir(exist_ok=True);env[name]=str(rt/child)
    fragment=(HERE/'temporary-noindex.Caddyfile').read_text()
    literal=''.join('    '+line+'\n' for line in fragment.splitlines())
    inner=(HERE/'candidate-QS.Caddyfile').read_text()
    assert inner.count(literal)==1
    inner=inner.replace(literal,f'    import "{HERE / "temporary-noindex.Caddyfile"}"\n',1)
    inner=inner.replace(f'qshair.com.ua, {TEMP} {{',f'http://qshair.com.ua:{a.internal_port}, http://{TEMP}:{a.internal_port} {{\n    bind 127.0.0.1',1)
    inner=inner.replace('www.qshair.com.ua {',f'http://www.qshair.com.ua:{a.internal_port} {{\n    bind 127.0.0.1',1)
    start=inner.index('    @forms path ');end=inner.index('    handle /api/* {',start)
    # Preview never contacts the production-style upstream, even on direct internal access.
    inner=inner[:start]+'''    @forms path /api/forms /api/forms/status /api/forms/capabilities
    handle @forms {
        respond "LOCAL preview: no API or submission" 403
    }
'''+inner[end:]
    inner=inner.replace('root * /srv/hair-sites/qc/current',f'root * "{ROOT / "site"}"')
    csp="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; connect-src 'none'; frame-src 'none'; form-action 'none'; base-uri 'self'; object-src 'none'"
    fronts=[]
    for port,host,label in [(a.apex_port,'qshair.com.ua','apex'),(a.temporary_port,TEMP,'temporary')]:
        overlay=rt/label;overlay.mkdir(exist_ok=True)
        config={'schema':2,'mode':'local_preview','origin':f'http://127.0.0.1:{port}','preview':True,'measurement':{'enabled':False,'ga4_id':None,'enhanced_measurement_disabled':True,'ads_import_approved':False}}
        (overlay/'site-config.js').write_text('window.QS_SITE_CONFIG = '+json.dumps(config)+';\n')
        fronts.append(f'''http://127.0.0.1:{port} {{
    bind 127.0.0.1
    header {{
        Content-Security-Policy "{csp}"
        Cache-Control "no-store"
        X-QS-Preview "LOCAL-only; represented-host={host}; no-forms-no-metrics"
    }}
    @unsafe not method GET HEAD
    handle @unsafe {{
        respond "LOCAL preview: writes disabled" 403
    }}
    handle /api/* {{
        respond "LOCAL preview: API disabled" 403
    }}
    handle /__headers {{
        root * "{rt / 'headers'}"
        rewrite * /index.html
        file_server
    }}
    handle {{
        reverse_proxy 127.0.0.1:{a.internal_port} {{
            header_up Host {host}
        }}
    }}
}}
''')
    # Disable metrics without changing the candidate's production runtime config.
    # The same inner server still evaluates the real host matcher for this overlay.
    marker=f'http://qshair.com.ua:{a.internal_port}, http://{TEMP}:{a.internal_port} {{\n    bind 127.0.0.1\n'
    overlays=''
    for name,h in [('apex','qshair.com.ua'),('temporary',TEMP)]:
        overlays+=f'''    @config_{name} {{
        host {h}
        path /site-config.js
    }}
    handle @config_{name} {{
        root * "{rt / name}"
        file_server
    }}
'''
    assert marker in inner;inner=inner.replace(marker,marker+overlays,1)
    conf=rt/'Caddyfile'
    conf.write_text('{\n    admin off\n    auto_https off\n}\n'+inner+'\n'+'\n'.join(fronts))
    binary=str(a.caddy.resolve())
    for action in ['adapt','validate']:
        r=subprocess.run([binary,action,'--config',str(conf),'--adapter','caddyfile'],env=env,capture_output=True,text=True)
        (rt/(action+'.stdout')).write_text(r.stdout);(rt/(action+'.stderr')).write_text(r.stderr);r.check_returncode()
    if not a.prepare_only:os.execve(binary,[binary,'run','--config',str(conf),'--adapter','caddyfile'],env)

if __name__=='__main__':main()
