"""Final owner-selected five result photos; opaque full-frame WebP, Pillow13 tool."""
from pathlib import Path
import argparse,hashlib,json,subprocess
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--decoded',type=Path,required=True);p.add_argument('--manifest',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);a.decoded.mkdir(parents=True,exist_ok=True)
rows=[]
for key,ext in [('4188','HEIC'),('4225','HEIC'),('7991','HEIC'),('7992','HEIC'),('7993','JPG')]:
 source=Path('/Users/a1/Desktop/reference/блок про наращивание')/f'IMG_{key}.{ext}';digest=hashlib.sha256(source.read_bytes()).hexdigest()
 if key=='7993':assert digest=='2a5e5661680f58f7f394edd5e168cdc58602a13ad4dfd640c897fec6524b0998'
 png=a.decoded/(key+'.png')
 if key=='7993':im=Image.open(source).convert('RGB') # preserve small original736x982; no sips upscaling
 else:
  subprocess.run(['sips','-Z','2240','-s','format','png',str(source),'--out',str(png)],check=True,capture_output=True);im=Image.open(png).convert('RGB')
 if key in ['4188','4225']:im=im.transpose(Image.Transpose.ROTATE_270)
 outputs=[]
 for width in sorted({480,min(1120,im.width)}):
  assert width<=im.width;height=round(im.height*width/im.width);dest=a.output/f'service-work-{key}-{width}.webp';im.resize((width,height),Image.Resampling.LANCZOS).save(dest,'WEBP',quality=88,method=6);assert Image.open(dest).convert('RGBA').getchannel('A').getextrema()==(255,255)
  outputs.append({'path':'img/optimized/'+dest.name,'width':width,'height':height,'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'alpha':[255,255]})
 rows.append({'id':key,'source':str(source),'source_sha256':digest,'decoded_upright_dimensions':list(im.size),'orientation':'clockwise90 full frame' if key in ['4188','4225'] else 'native decode','outputs':outputs})
a.manifest.write_text(json.dumps({'selection':'Final five only, in owner order; IMG_7966.PNG and editorial IMG_8593 excluded','conversion':'sips PNG max2240; Pillow13 RGB WebP88/method6 LANCZOS downscale, full frame, no retouch/AI/crop/upscale','slides':rows},ensure_ascii=False,indent=2)+'\n')
