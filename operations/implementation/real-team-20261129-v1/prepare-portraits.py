"""Owner portrait downscale/full-frame contain. Requires Pillow; no retouch/crop."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from PIL import Image, ImageOps
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--artifacts',type=Path,required=True)
    args=parser.parse_args();base=args.artifacts.resolve(strict=True)
    root=Path(__file__).resolve().parents[3]
    rows=json.loads((base/'source-portraits.json').read_text())
    originals=base/'originals';originals.mkdir(exist_ok=True)
    assets=[]
    for row in rows:
        source=Path(row['source']);assert digest(source)==row['source_sha256']
        archived=originals/(row['id']+'.jpg');shutil.copyfile(source,archived)
        image=ImageOps.exif_transpose(Image.open(source)).convert('RGB')
        image.thumbnail((640,800),Image.Resampling.LANCZOS)
        offset=((640-image.width)//2,(800-image.height)//2)
        canvas=Image.new('RGB',(640,800),'#1b2016');canvas.paste(image,offset)
        name='img/optimized/team-'+row['id']+'.webp';output=root/'site'/name
        canvas.save(output,'WEBP',quality=90,method=6,exif=b'',icc_profile=b'',xmp=b'')
        with Image.open(output) as check:
            assert check.size==(640,800) and not check.getexif()
            assert not any(check.info.get(k) for k in ['exif','icc_profile','xmp'])
        assert output.stat().st_size<=180*1024
        assets.append({**row,'archived_original':str(archived),'public_path':name,'width':640,'height':800,
                       'content_dimensions':list(image.size),'padding_offset':list(offset),
                       'recipe':'EXIF transpose; downscale-only LANCZOS; centered full-frame contain; background #1b2016; WebP90/method6; metadata stripped; no crop/retouch',
                       'bytes':output.stat().st_size,'asset_sha256':digest(output)})
    (base/'portrait-manifest.json').write_text(json.dumps({'schema':'qs.owner-team-portraits.v1','assets':assets},ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'portraits':len(assets),'total_bytes':sum(a['bytes'] for a in assets),'per_image_bytes':[a['bytes'] for a in assets]}))
if __name__=='__main__':main()
