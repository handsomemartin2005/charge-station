import pymupdf as f,zipfile
from pathlib import Path
from PIL import Image,ImageChops,ImageStat
src=f.open('EV_Beijing_V9_完整研究论文.pdf');assert len(src)==114
base=Path('汇报材料'); out=f.open();pdf=base/'V9全文缩略图_每页6版.pdf';bg=(0.91,0.93,0.95);rects=[]
for i,p in enumerate(src):
 j=i%6
 if not j:
  q=out.new_page(width=1110,height=1060);q.draw_rect(q.rect,color=None,fill=bg)
 x=15+j%3*365;y=14+j//3*520
 r=f.Rect(x,y,x+350,y+490);q.draw_rect(r,color=(.76,.8,.84),fill=(1,1,1),width=.6);q.show_pdf_page(r,src,i);rects.append(r)
 q.insert_text((x+159,y+508),f'{i+1:03}',fontsize=14,fontname='hebo',color=(.16,.26,.38))
out.set_toc([[1,f'{k*6+1:03} - {k*6+6:03}',k+1] for k in range(19)]);out.save(pdf,garbage=3,deflate=True);out.close();out=f.open(pdf);assert len(out)==19
with zipfile.ZipFile(base/'V9全文缩略图_19张PNG.zip','w') as z:
 for k,q in enumerate(out):
  pix=q.get_pixmap(matrix=f.Matrix(2,2));z.writestr(f'V9_{6*k+1:03}-{6*k+6:03}.png',pix.tobytes('png'))
  im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
  if k==1:im.resize((888,848)).save(base/'V9全文缩略图_007-012.jpg',quality=92)
  for j in range(6):
   i=k*6+j;r=rects[i];cell=im.crop(tuple(round(c*2) for c in r)).resize((70,98));p=src[i];u=p.get_pixmap(matrix=f.Matrix(.25,.25));a=Image.frombytes('RGB',(u.width,u.height),u.samples);a.thumbnail((70,98));ref=Image.new('RGB',(70,98),'white');ref.paste(a,((70-a.width)//2,(98-a.height)//2));err=ImageStat.Stat(ImageChops.difference(cell,ref)).mean
   if max(err)>15: print(i+1,err)
print(len(out),len(rects),pdf.stat().st_size)
