import glob,pymupdf as fitz,json,re
from difflib import SequenceMatcher
d=fitz.open(glob.glob('汇报材料/北*V8*图.pdf')[0]);a=json.load(open('.v8speech/slides.json'));clean=lambda s:re.sub(r'\s','',s)
for i,p in enumerate(d,1):
 r=SequenceMatcher(None,clean(a[i-1]),clean(p.get_text()),autojunk=False).ratio()
 if r<.89:print(i,r)
 p.get_pixmap(matrix=fitz.Matrix(1.6,1.6)).save(f'.v8speech/{i}.jpg',jpg_quality=90)
