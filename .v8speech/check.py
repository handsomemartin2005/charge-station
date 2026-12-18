import pymupdf,glob,re
from PIL import Image
d=pymupdf.open(glob.glob('汇报材料/*V8逐页解说稿.pdf')[0]);print(len(d));img=Image.new('RGB',(1100,9*190),'#cccccc');lines=open('.v8speech/text.txt',encoding='utf-8-sig').read().splitlines();clean=lambda s:re.sub(r'\s|\|','',s)
for i,p in enumerate(d):
 if i>=68 or clean(lines[i]) not in clean(p.get_text()):print('check',i+1,len(p.get_text()))
 pix=p.get_pixmap(matrix=pymupdf.Matrix(.22,.22));img.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(i%8*137,i//8*190))
img.save('.v8speech/check.jpg')
