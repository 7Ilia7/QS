"""Generate static SEO and public measurement settings from one reviewed config."""
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
def origin(value):
    if not isinstance(value,str): raise ValueError('HTTPS origin required')
    u=urlsplit(value)
    if u.scheme!='https' or not u.hostname or u.username or u.password or u.port or u.path or u.query or u.fragment:
        raise ValueError('HTTPS origin only, without path, credentials, port, query or fragment')
    if not re.fullmatch(r'[a-z0-9]+(?:[a-z0-9.-]*[a-z0-9])?\.[a-z]{2,}',u.hostname): raise ValueError('Invalid host')
    return value

def validate(c):
    if c['schema']!=2 or c['mode'] not in ('draft','production'): raise ValueError('Invalid site mode')
    current=origin(c['canonical_origin'])
    if type(c['indexing_enabled']) is not bool: raise ValueError('Explicit indexing decision required')
    if c['mode']=='production' and (c['domain_ownership_verified'] is not True or current.endswith('.sslip.io')): raise ValueError('Verified permanent origin required')
    if c['indexing_enabled'] and c['mode']!='production': raise ValueError('Draft indexing is not allowed')
    m=c['measurement']
    if type(m['enabled']) is not bool or type(m['ads_import_approved']) is not bool: raise ValueError('Boolean measurement settings required')
    if m['ga4_id'] is not None and not re.fullmatch(r'G-[A-Z0-9]{6,16}',m['ga4_id']): raise ValueError('Invalid GA4 ID')
    if m['enabled'] and (c['mode']!='production' or not m['ga4_id'] or m.get('enhanced_measurement_disabled') is not True): raise ValueError('Measurement requires permanent origin, GA4 ID and confirmed disabled stream enhanced measurement')
    if m['ads_import_approved'] and not m['enabled']: raise ValueError('Ads import requires enabled measurement and separate approval')
    return current

def outputs(root=ROOT):
    c=json.loads((root/'release/site-settings.json').read_text()); base=validate(c)
    title='Нарощування волосся у Києві — Quality Service Hair'
    desc='Мікрокапсульне нарощування волосся у Києві: натуральні пасма, підбір довжини й об’єму. Роботи, ціни та безкоштовна консультація в Quality Service Hair.'
    robots='index, follow' if c['indexing_enabled'] else 'noindex, nofollow, noarchive'
    business={'@context':'https://schema.org','@type':'HairSalon','@id':base+'/#studio','name':'Quality Service Hair','url':base+'/','image':base+'/img/optimized/hero-1120.webp','telephone':'+380985601157','address':{'@type':'PostalAddress','addressLocality':'Київ','streetAddress':'вул. Набережно-Рибальська, 27','addressCountry':'UA'},'sameAs':['https://www.instagram.com/qualityservice.hair'],'priceRange':'₴₴','openingHoursSpecification':{'@type':'OpeningHoursSpecification','dayOfWeek':['https://schema.org/'+d for d in ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']],'opens':'10:00','closes':'20:00'}}
    out={}
    for name in ['index.html','privacy.html']:
        path='' if name=='index.html' else name
        t=title if not path else 'Конфіденційність — Quality Service Hair'
        d=desc if not path else 'Контакти, обробка заявки, налаштування згоди та використання аналітики на сайті Quality Service Hair.'
        tags=['<!-- site-metadata:start -->',f'<title>{html.escape(t)}</title>',f'<meta name="description" content="{html.escape(d,quote=True)}">',f'<meta name="robots" content="{robots}">',f'<link rel="canonical" href="{base}/{path}">',f'<meta property="og:url" content="{base}/{path}">',f'<meta property="og:title" content="{html.escape(t,quote=True)}">',f'<meta property="og:description" content="{html.escape(d,quote=True)}">','<meta property="og:type" content="website">','<meta property="og:locale" content="uk_UA">','<meta property="og:site_name" content="Quality Service Hair">',f'<meta property="og:image" content="{base}/img/optimized/hero-1120.webp">','<meta property="og:image:alt" content="Довге каштанове волосся — робота Quality Service Hair">','<meta name="twitter:card" content="summary_large_image">']
        if not path: tags.append('<script type="application/ld+json">'+json.dumps(business,ensure_ascii=False,separators=(',',':'))+'</script>')
        tags.append('<!-- site-metadata:end -->')
        source=(root/'site'/name).read_text()
        if '<!-- site-metadata:start -->' not in source:
            source=re.sub(r'<title>.*?</title>|<meta\s+(?:name="(?:description|robots|twitter:card)"|property="og:[^"]+")[^>]*>|<link rel="canonical"[^>]*>|<script type="application/ld\+json">.*?</script>','',source,flags=re.S)
            source=source.replace('</head>','<!-- site-metadata:start --><!-- site-metadata:end -->\n</head>')
        rendered=re.sub(r'<!-- site-metadata:start -->.*?<!-- site-metadata:end -->','\n'.join(tags),source,flags=re.S)
        out['site/'+name]='\n'.join(line.rstrip() for line in rendered.splitlines())+'\n'
    out['site/robots.txt']='User-agent: *\n'+('Allow: /\nSitemap: '+base+'/sitemap.xml\n' if c['indexing_enabled'] else 'Disallow: /\n# Indexing remains disabled independently of domain and measurement configuration.\n')
    urls=[base+'/'] if c['indexing_enabled'] else []
    out['site/sitemap.xml']='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>\n'
    runtime={'schema':2,'mode':c['mode'],'origin':base,'measurement':c['measurement']}
    out['site/site-config.js']='/* Generated by automation/site_metadata.py; public settings, never credentials. */\nwindow.QS_SITE_CONFIG = '+json.dumps(runtime,ensure_ascii=False,separators=(',',':'))+';\n'
    return out

def check(root=ROOT):
    for name,content in outputs(root).items():
        if not (root/name).exists() or (root/name).read_text()!=content: raise ValueError('Metadata/config drift: '+name+'; run automation/site_metadata.py')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
    if a.check: check()
    else:
        for name,content in outputs().items(): (ROOT/name).write_text(content)
    print('site metadata/config '+('verified' if a.check else 'generated')+'; no domain/network activation')
