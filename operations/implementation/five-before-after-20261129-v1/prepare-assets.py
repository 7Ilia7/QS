"""Normalize owner-supplied full frames; no crop, alignment, retouch or invention.
Requires Pillow. Originals and provenance stay in the external artifact directory.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from PIL import Image, ImageOps

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--inspection',type=Path,required=True)
    parser.add_argument('--artifacts',type=Path,required=True)
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[3]
    originals=args.artifacts/'originals'
    originals.mkdir(parents=True,exist_ok=True)
    rows=json.loads(args.inspection.read_text())
    assert [(r['pair'],r['side']) for r in rows]==[(i,s) for i in range(1,6) for s in ('before','after')]
    assets=[]
    for row in rows:
        source=Path(row['source'])
        assert digest(source)==row['sha256']
        saved=originals/f"pair-{row['pair']:02d}-{row['side']}.jpg"
        shutil.copyfile(source,saved)
        image=ImageOps.exif_transpose(Image.open(source)).convert('RGB')
        original_size=image.size
        image.thumbnail((960,1200),Image.Resampling.LANCZOS)
        offset=((960-image.width)//2,(1200-image.height)//2)
        canvas=Image.new('RGB',(960,1200),'#24281e')
        canvas.paste(image,offset)
        name=f"img/optimized/case-{row['pair']:02d}-{row['side']}.webp"
        output=root/'site'/name
        canvas.save(output,'WEBP',quality=84,method=6,exif=b'',icc_profile=b'',xmp=b'')
        with Image.open(output) as check:
            assert check.size==(960,1200)
            assert not check.getexif()
            assert not any(check.info.get(k) for k in ('exif','icc_profile','xmp'))
        assert output.stat().st_size<=200*1024
        assets.append({**row,'archived_original':str(saved),'original_dimensions':list(original_size),
                       'public_path':name,'width':960,'height':1200,'content_dimensions':list(image.size),
                       'padding_offset':list(offset),'normalization':'full-frame contain, centered solid padding, no crop or upscaling',
                       'webp_quality':84,'bytes':output.stat().st_size,'asset_sha256':digest(output)})
    manifest={'schema':'qs.owner-pairs.v1','order':'owner message1-5; first attachment BEFORE, second AFTER',
              'metadata':'procedure/grams/master unknown and null','assets':assets}
    (args.artifacts/'asset-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'images':len(assets),'total_bytes':sum(r['bytes'] for r in assets),'max_bytes':max(r['bytes'] for r in assets)}))

if __name__=='__main__':
    main()
