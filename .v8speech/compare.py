import pymupdf as f,glob,re
from pathlib import Path
src=Path('E:/WeChatFiles/xwechat_files/wxid_1kvovtviesz622_5009/msg/file/2026-11/统计建模(匿名无致谢封面)(1).pdf'); ds=[f.open(src),f.open('EV_Beijing_V8.pdf')];a,b=[[p.get_text() for p in d] for d in ds]
clean=lambda t:re.sub('[^\u4e00-\u9fff]','',t)
x=clean(''.join(a[:1]+a[5:37]));y=clean(''.join(b[:104]));print(len(x),len(y))
for n in range(8,35):
 hits={x[i:i+n] for i in range(len(x)-n+1)} & {y[i:i+n] for i in range(len(y)-n+1)}
 print(n,len(hits),list(hits)[:6]);
 if not hits:break
for d in ds:print(len(set(q['digest'] for p in d for q in p.get_image_info(hashes=True))))
print('same images',len(set.intersection(*[set(q['digest'] for p in d for q in p.get_image_info(hashes=True)) for d in ds])))
print(a[5][:100],a[8][:350],a[25][:320],b[0][:520]);print([(i+1,l)for i,p in enumerate(b)for l in p.splitlines() if re.search('深圳|Stackelberg|主从博弈|双重优惠|合作博弈|三方|双重激励',l)][:14])
from PIL import Image
im=Image.new('RGB',(1200,440),'white')
for j,(di,idx) in enumerate([(0,7),(0,25),(1,7),(1,94)]):
 p=ds[di][idx];pix=p.get_pixmap(matrix=f.Matrix(.49,.49));im.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(j*300,0))
im.save('.v8speech/cmp.png')
