import pymupdf as f,glob,re,pptx
from PIL import Image
D=f.open(glob.glob('*预览.pdf')[0]);P=pptx.Presentation(glob.glob('*汇报.pptx')[0]);print(len(D),sum(bool(s.notes_slide.notes_text_frame.text) for s in P.slides),len([q for s in P.slides for q in s.shapes if q.has_table]));out=Image.new('RGB',(1280,1080),'white');norm=lambda t:re.sub(r'\s','',t)
for i,p in enumerate(D):
 s=P.slides[i];t=norm(p.get_text());
 for sh in s.shapes:
  for v in ([sh.text] if sh.has_text_frame else [cell.text for cell in sh.table.iter_cells()] if sh.has_table else []):
   if norm(v) not in t: print(i+1,v[:14]);
 if i in [0,3,5,12,18,28,44,52,55,60,62,63]:
  j=[0,3,5,12,18,28,44,52,55,60,62,63].index(i);pix=p.get_pixmap(matrix=f.Matrix(.4444,.4444));out.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(j%3*427,j//3*270))
out.save('talk/review.png')
