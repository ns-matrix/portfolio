import json, pathlib, subprocess
root=pathlib.Path('assets/artwork')
items=[]
for p in root.rglob('*'):
    if not p.is_file() or p.suffix.lower() not in {'.jpg','.jpeg','.png','.webp','.gif','.avif'}: continue
    dates=subprocess.check_output(['git','log','--follow','--diff-filter=A','--format=%cI','--',str(p)],text=True).splitlines()
    if not dates: continue
    items.append(dict(path=p.as_posix(),title=p.stem.replace('-',' ').replace('_',' ').title(),category=p.parent.name,date=dates[-1]))
pathlib.Path('data').mkdir(exist_ok=True)
pathlib.Path('data/artwork-gallery.json').write_text(json.dumps(sorted(items,key=lambda x:x['date'],reverse=True),indent=2)+'\n')
