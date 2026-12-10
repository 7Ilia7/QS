"""Owner map; native HEIC decode + opaque full-frame WebP. Pillow13 tool only."""
from pathlib import Path
import argparse,hashlib,json,subprocess
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--decoded',type=Path,required=True);p.add_argument('--manifest',type=Path,required=True);a=p.parse_args()
items=[('8593','Нарощування','/Users/a1/Desktop/reference/блок про наращивание/IMG_8593.HEIC'),('8768','Стрижки й укладання','/Users/a1/Desktop/reference/укладка стрижка/IMG_8768.HEIC'),('9499','Догляд та реконструкція','/Users/a1/Desktop/reference/красивые фото под разные случаи /IMG_9499.HEIC'),('9504','Фарбування','/Users/a1/Desktop/reference/красивые фото под разные случаи /IMG_9504.JPG'),('5911','Біозавивка','/Users/a1/Desktop/reference/биозавивка/IMG_5911.HEIC')]
a.output.mkdir(parents=True,exist_ok=True);a.decoded.mkdir(parents=True,exist_ok=True);rows=[]
for key,service,name in items:
 source=Path(name);png=a.decoded/(key+'.png');subprocess.run(['sips','-Z','2240','-s','format','png',str(source),'--out',str(png)],check=True,capture_output=True);im=Image.open(png).convert('RGB')
 if key=='9499':im=im.transpose(Image.Transpose.ROTATE_270)
 outputs=[]
 for width in [480,1120]:
  height=round(im.height*width/im.width);dest=a.output/f'service-{key}-{width}.webp';assert width<=im.width;im.resize((width,height),Image.Resampling.LANCZOS).save(dest,'WEBP',quality=86,method=6);assert Image.open(dest).convert('RGBA').getchannel('A').getextrema()==(255,255)
  outputs.append({'path':'img/optimized/'+dest.name,'width':width,'height':height,'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'alpha':[255,255]})
 rows.append({'id':key,'service':service,'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'decoded_upright_dimensions':list(im.size),'orientation':'clockwise90 full frame' if key=='9499' else 'native decode','outputs':outputs})
a.manifest.write_text(json.dumps({'conversion':'sips PNG max2240 full frame; Pillow13 RGB WebP86/method6 LANCZOS downscale; no retouch/AI/crop/upscale, metadata omitted','owner_mapping':rows},ensure_ascii=False,indent=2)+'\n')
