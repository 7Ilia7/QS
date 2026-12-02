"""Actual local native Caddy and existing GET-only App checks; never POST."""
from pathlib import Path
import argparse,hashlib,html,json,urllib.request,urllib.error
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
APEX='https://qshair.com.ua';OLD='https://quality-service-hair.165-245-223-138.sslip.io'
p=argparse.ArgumentParser();p.add_argument('--runtime',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();rows=[]
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect())
def check(port,path,status=200,head=False,origin=None,host=None,location=None,body=None):
    headers={}
    if origin is not None:headers['Origin']=origin
    if host:headers['Host']=host
    req=urllib.request.Request(f'http://127.0.0.1:{port}'+path,headers=headers,method='HEAD' if head else 'GET')
    try:r=opener.open(req,timeout=5)
    except urllib.error.HTTPError as e:r=e
    with r:actual=r.read();code=r.status;h=dict((k.lower(),v) for k,v in r.headers.items())
    row={'port':port,'path':path,'method':req.method,'origin':origin,'host':host,'HTTP':code,'location':h.get('location'),'X-Robots-Tag':h.get('x-robots-tag'),'sha256':hashlib.sha256(actual).hexdigest(),'bytes':len(actual)}
    row['PASS']=code==status and h.get('location')==location and h.get('x-robots-tag')==('noindex' if port==8077 or host==OLD.removeprefix('https://') else None)
    if body is not None:row['PASS'] &= actual==(b'' if head else body)
    if head:row['PASS'] &= actual==b''
    rows.append(row);a.output.write_text(json.dumps({'checks':rows},indent=2)+'\n');assert row['PASS'],row
    return actual

for file in ['index.html','privacy.html','robots.txt','sitemap.xml','styles.css','script.js']:
    path='/' if file=='index.html' else '/'+file
    check(8076,path,body=(ROOT/'site'/file).read_bytes());check(8076,path,head=True)
for path in ['/','/home','/home/','/privacy.html','/robots.txt','/sitemap.xml','/styles.css','/img/optimized/logo.webp','/api/forms','/api/forms/capabilities','/not-a-route','/home?x=1&x=2&a=%2F']:
    for head in [False,True]:check(8077,path,410,head=head,body=b'410 Gone')
for alias in ['/home','/home/']:
    query='?x=1&x=2&a=%2F'
    for head in [False,True]:check(8076,alias+query,308,head=head,location='/'+query)
for origin,status in [(None,200),(APEX,200),(OLD,403),('https://www.qshair.com.ua',403),(APEX+'.evil.invalid',403),('http://127.0.0.1:8076',403)]:
    body=check(8076,'/api/forms/capabilities',status,origin=origin)
    assert json.loads(body)==({'estimate':{'version':1}} if status==200 else {'error':'origin','retry_safe':True})
for path in ['/','/home?x=1&x=2&a=%2F']:
    for head in [False,True]:check(8078,path,308,head=head,host='www.qshair.com.ua',location=APEX+path)
config=check(8076,'/site-config.js');assert b'"enabled": false' in config

target=a.runtime/'owner';target.mkdir(exist_ok=True)
caps=[r for r in rows if r['port']==8076 and r['path']=='/api/forms/capabilities']
table=''.join('<tr><td>'+html.escape(str(r['origin']))+'</td><td>'+str(r['HTTP'])+'</td></tr>' for r in caps)
(target/'index.html').write_text('<!doctype html><html lang="uk"><meta charset="utf-8"><title>QS — локальний план виведення адреси</title><h1>Локальний кандидат: тимчасовий адрес → 410</h1><p><a href="http://127.0.0.1:8076/">Основний сайт</a> · <a href="http://127.0.0.1:8077/">Тимчасовий адрес: 410 Gone</a></p><p>Production працює без змін. Фаза1: новий apex readback перевірив46публічних файлів. Фаза2 показана лише локально. Аналітика та надсилання форм вимкнені.</p><h2>Реальний локальний GET capabilities, існуючий backend у single-origin mode</h2><table border="1"><tr><th>Origin</th><th>HTTP</th></tr>'+table+'</table><p>Реальних заявок, секретів, Telegram та Google немає. Ledger і sender не створюються. Це GET-перевірка доступу, не доказ доставки заявки.</p></html>')
a.output.write_text(json.dumps({'result':'PASS','passed':len(rows),'checks':rows,'provider_actions':0,'POSTs':0,'store_or_secret_configuration_used':False,'scope':'Actual loopback Caddy + existing App/GET origin gate with no store/provider; no systemd execution or production changes'},indent=2)+'\n');print(json.dumps({'result':'PASS','checks':len(rows)}))
