import pymupdf as f,glob,re
from PIL import Image
new=f.open(glob.glob('EV_Beijing_V9*.pdf')[0]);old=f.open('EV_Beijing_V8.pdf');z=Image.new('RGB',(1300,930),'white');print(new[1].get_text()[165:280]);
for i,p in enumerate([p for p in new if p.rect.width>700]):
 print(p.number+1,p.get_text()[-65:]);pm=p.get_pixmap(matrix=f.Matrix(.77,.77));z.paste(Image.frombytes('RGB',(pm.width,pm.height),pm.samples),(i%2*650,i//2*465))
z.save('talk/methods.png');
for n in range(6,107):
 k=n+2+sum(n>i for i in [7,28,44,51,85,85]);a=old[n-1];b=new[k-1];clip=f.Rect(0,0,595,780);assert a.get_text(clip=clip)==b.get_text(clip=clip),n
for i in range(2,6):
 p=new[i];ws=sorted([w for w in p.get_text('words') if w[2]>504 and w[4].isdigit()],key=lambda w:w[1]);ls=[l for l in p.get_links() if l.get('page',0)>6];print(i,len(ws),len(ls),[(w[4],l['page']-6) for w,l in zip(ws,ls) if int(w[4])!=l['page']-6][:6]);
