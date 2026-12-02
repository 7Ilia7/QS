"""Only an exact retired-host block; preserve apex handlers and www text."""
from pathlib import Path
import argparse,difflib
HERE=Path(__file__).resolve().parent
TEMP='quality-service-hair.165-245-223-138.sslip.io'
p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
before=(HERE/'baseline-QS.Caddyfile').read_text();after=before
for name,prefix in [('temporary-noindex.Caddyfile','    '),('temporary-error-noindex.Caddyfile','        ')]:
    addition=''.join(prefix+x+'\n' for x in (HERE/name).read_text().splitlines());assert after.count(addition)==1;after=after.replace(addition,'',1)
marker=f'qshair.com.ua, {TEMP} {{\n';assert after.count(marker)==1;after=after.replace(marker,'qshair.com.ua {\n',1)
gone=f'''http://{TEMP}, https://{TEMP} {{
    header X-Robots-Tag "noindex"
    header Cache-Control "no-store"
    respond "410 Gone" 410
    log {{
        output discard
    }}
}}
'''
assert after.count('www.qshair.com.ua {')==1;after=after.replace('www.qshair.com.ua {',gone+'www.qshair.com.ua {',1)
diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='baseline-QS.Caddyfile',tofile='candidate-QS.Caddyfile'))
for name,text in [('candidate-QS.Caddyfile',after),('production.diff',diff)]:
    if a.check:assert (HERE/name).read_text()==text,name
    else:(HERE/name).write_text(text)
