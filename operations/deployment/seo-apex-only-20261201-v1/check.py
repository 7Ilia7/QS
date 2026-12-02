"""Actual loopback Caddy GET/HEAD, header scope, crawler and routing checks."""
from pathlib import Path
import argparse,datetime,hashlib,html,json,subprocess,tempfile
from urllib.robotparser import RobotFileParser
import xml.etree.ElementTree as ET
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
TEMP='quality-service-hair.165-245-223-138.sslip.io'
ap=argparse.ArgumentParser();ap.add_argument('--runtime',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
allow=json.loads((ROOT/'release/allowlist.json').read_text())['public'];rows=[];samples=[]

def request(port,path,host=None,head=False,expected=200,location=None,extra=None,expected_header=None):
    with tempfile.TemporaryDirectory() as tmp:
        hp,bp=Path(tmp)/'h',Path(tmp)/'b'
        cmd=['/usr/bin/curl','--noproxy','*','--path-as-is','-sS','--max-time','8','-D',str(hp),'-o','/dev/null' if head else str(bp),'-w','%{http_code}\n%{size_download}',*(['--head'] if head else []),*(['-H','Host: '+host] if host else []),*(extra or []),f'http://127.0.0.1:{port}{path}']
        p=subprocess.run(cmd,capture_output=True,text=True,check=True)
        raw=hp.read_text();headers={k.lower():v for k,v in (s.split(': ',1) for s in raw.splitlines() if ': ' in s)}
        code,download=p.stdout.splitlines();body=bp.read_bytes() if bp.exists() else b''
        x=headers.get('x-robots-tag');desired=('noindex' if port==8074 or host==TEMP else None) if expected_header is None else expected_header
        row={'port':port,'path':path,'host':host,'method':'HEAD' if head else 'GET','HTTP':int(code),'X-Robots-Tag':x,'location':headers.get('location'),'download':float(download),'sha256':hashlib.sha256(body).hexdigest() if not head else None}
        row['PASS']=int(code)==expected and x==desired and headers.get('location')==location and (not head or float(download)==0)
        rows.append(row);a.output.write_text(json.dumps({'checks':rows},indent=2)+'\n');assert row['PASS'],row
        if not head and path in ['/','/styles.css','/img/optimized/logo.webp']:samples.append({'row':row,'raw':raw})
        return body,headers

for port,label in [(8073,'apex'),(8074,'temporary')]:
    for name in allow:
        path='/' if name=='index.html' else '/'+name
        body,h=request(port,path)
        actual=(a.runtime/label/'site-config.js').read_bytes() if name=='site-config.js' else (ROOT/'site'/name).read_bytes()
        assert body==actual,name
    for path in ['/','/privacy.html','/styles.css','/script.js','/robots.txt','/sitemap.xml']:
        request(port,path,head=True)
    for alias in ['/home','/home/']:
        query='?utm_source=local-qa&x=1&x=2&a=%2F'
        for head in [False,True]:request(port,alias+query,head=head,expected=308,location='/'+query)
    for path in ['/homepage','/home/child','/HOME','/missing-file']:
        body,h=request(port,path,expected=502);assert body==b'{"error":"proxy_unavailable","retry_safe":false}'
    video=next(n for n in allow if n.endswith('.mp4'))
    body,h=request(port,'/'+video,expected=206,extra=['-H','Range: bytes=0-15']);assert body==(ROOT/'site'/video).read_bytes()[:16]
    body,h=request(port,'/styles.css');request(port,'/styles.css',expected=304,extra=['-H','If-None-Match: '+h['etag']])
    robots,_=request(port,'/robots.txt');rp=RobotFileParser();rp.parse(robots.decode().splitlines())
    assert b'Disallow:' not in robots and all(rp.can_fetch('Googlebot',f'http://127.0.0.1:{port}'+path) for path in ['/','/privacy.html','/styles.css', '/'+video])
    sitemap,_=request(port,'/sitemap.xml');locs=[x.text for x in ET.fromstring(sitemap).findall('{*}url/{*}loc')];assert locs==['https://qshair.com.ua/']
    body,_=request(port,'/site-config.js');assert b'"enabled": false' in body and b'"ga4_id": null' in body

request(8075,'/home?x=1',host='www.qshair.com.ua',expected=308,location='https://qshair.com.ua/home?x=1')
for host in ['qshair.com.ua',TEMP]:
    request(8075,'/api/forms/capabilities',host=host,expected=403)
request(8075,'/',host=TEMP+'.evil',expected=200)
# Unknown host has no site match/body; this checks the header is not a suffix wildcard.
target=a.runtime/'headers';target.mkdir(exist_ok=True)
links='<p><a href="http://127.0.0.1:8073/">Основний домен — локально</a> · <a href="http://127.0.0.1:8074/">Тимчасовий адрес — локально</a></p>'
table=''.join('<tr>'+''.join('<td>'+html.escape(str(v))+'</td>' for v in [s['row']['port'],s['row']['path'],s['row']['HTTP'],s['row']['X-Robots-Tag'] or 'відсутній'])+'</tr>' for s in samples)
raw=''.join('<h3>'+html.escape(f"{s['row']['port']} {s['row']['path']}")+'</h3><pre>'+html.escape(s['raw'])+'</pre>' for s in samples)
(target/'index.html').write_text('<!doctype html><html lang="uk"><meta charset="utf-8"><title>Локальна перевірка індексації QS</title><h1>Індексація: два локальні прев’ю</h1>'+links+'<p>Реальні GET-відповіді локального Caddy, збережені '+datetime.datetime.now(datetime.timezone.utc).isoformat()+'. Це перевірка кандидата; production не змінено. Аналітика та форми вимкнені.</p><table border="1"><tr><th>Порт</th><th>Шлях</th><th>HTTP</th><th>X-Robots-Tag</th></tr>'+table+'</table>'+raw+'</html>')
a.output.write_text(json.dumps({'result':'PASS','checks':rows,'passed':len(rows),'scope':'Actual native local Caddy, exact production host header fragments, preview-only upstream/analytics isolation','POSTs':0,'external_requests':0,'robots_allows_Googlebot':True,'sitemap_exact':['https://qshair.com.ua/'],'diagnostic_page':str(target/'index.html')},indent=2)+'\n')
print(json.dumps({'result':'PASS','checks':len(rows)}))
