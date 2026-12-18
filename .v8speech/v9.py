import pymupdf as f,glob,re
from pathlib import Path
d=f.open(glob.glob('*V9*论文.pdf')[0]);print(len(d));
for p in d:
 bs=p.get_text('blocks');caps=[(round(b[1]),b[4][:19]) for b in bs if re.match(r'图\s*\d+',b[4])];items=[tuple(round(k) for k in t['bbox']) for t in p.get_image_info() if t['bbox'][2]-t['bbox'][0]>160];
 if caps or items:print(p.number+1,caps,items)
