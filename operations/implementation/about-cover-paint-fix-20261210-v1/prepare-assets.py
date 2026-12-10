"""Reproduce opaque full-frame owner WebP assets. Requires Pillow13 tool only."""
from pathlib import Path
import argparse,hashlib,json
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--manifest',type=Path,required=True);a=p.parse_args()
digest=lambda b:hashlib.sha256(b).hexdigest()
assert digest(a.source.read_bytes())=='c282be717241d97ab15c22b795d0dd4bd25443096716db74efc2953b2d451166'
im=Image.open(a.source);assert im.mode=='RGB' and im.size==(1672,941)
a.output.mkdir(parents=True,exist_ok=True);rows=[]
for width in [640,1120,1672]:
 height=round(im.height*width/im.width);target=a.output/f'about-cover-{width}.webp'
 im.resize((width,height),Image.Resampling.LANCZOS).save(target,'WEBP',quality=88,method=6)
 decoded=Image.open(target).convert('RGBA');assert decoded.getchannel('A').getextrema()==(255,255)
 rows.append({'path':target.name,'width':width,'height':height,'bytes':target.stat().st_size,'sha256':digest(target.read_bytes()),'decoded_alpha':[255,255]})
a.manifest.write_text(json.dumps({'owner_sha256':digest(a.source.read_bytes()),'source_mode':'RGB','original_dimensions':list(im.size),'conversion':'Pillow13 RGB opaque WebP quality88/method6 LANCZOS downscale only; full frame, no retouch/AI/crop/upscale/metadata','outputs':rows},indent=2)+'\n')
