import json, pathlib, subprocess, hashlib
from PIL import Image, ImageOps
thumbs=pathlib.Path('assets/artwork-thumbnails')
thumbs.mkdir(parents=True,exist_ok=True)
keep=set()
root=pathlib.Path('assets/artwork')
items=[]
for p in root.rglob('*'):
    if not p.is_file() or p.suffix.lower() not in {'.jpg','.jpeg','.png','.webp','.gif','.avif'}: continue
    dates=subprocess.check_output(['git','log','--follow','--diff-filter=A','--format=%cI','--',str(p)],text=True).splitlines()
    if not dates: continue
    thumb=thumbs/(hashlib.sha256(str(p).encode()).hexdigest()[:20]+'.webp')
    with Image.open(p) as im:
        im=ImageOps.exif_transpose(im).convert('RGBA')
        im.thumbnail((640,640))
        im.save(thumb,'WEBP',quality=82)
    keep.add(thumb)
    items.append(dict(thumbnail=thumb.as_posix(),path=p.as_posix(),title=p.stem.replace('-',' ').replace('_',' ').title(),category=p.parent.name,date=dates[-1]))
for old in thumbs.glob('*.webp'):
    if old not in keep: old.unlink()
pathlib.Path('data').mkdir(exist_ok=True)
pathlib.Path('data/artwork-gallery.json').write_text(json.dumps(sorted(items,key=lambda x:x['date'],reverse=True),indent=2)+'\n')
