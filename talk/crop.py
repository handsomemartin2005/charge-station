import pymupdf as f,re
from PIL import Image,ImageDraw,ImageChops
D=f.open('EV_Beijing_V8.pdf'); out=Image.new('RGB',(1100,8*138),'#cccccc'); draw=ImageDraw.Draw(out)
tops=[65,65,220,65,529,466,65,436,398,65,65,155,424,65,314,486,440,65,65,456,404,220,65,542,438,290,65,65,362,65,557,65,240,120,65,65,309,418,265,327,65,338,460,280,103,400,370]
i=0
for p in D:
 for b in p.get_text('blocks'):
  if not re.match(r'图\s*'+str(i+1)+r'\n',b[4]):continue
  pix=p.get_pixmap(clip=(55,tops[i],540,b[1]-2),matrix=f.Matrix(3,3));im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im=im.crop(ImageChops.difference(im,Image.new('RGB',im.size,'white')).getbbox());im.save(f'talk/f{i+1}.png');im.thumbnail((178,119));x=i%6*183;y=i//6*138;out.paste(im,(x,y+15));draw.text((x,y),str(i+1),fill='black');i+=1
out.save('talk/all.jpg')
