exec(open('talk/crop.py',encoding='utf-8-sig').read().split('i=0')[0]);import numpy as np,itertools
i=0
for p in D:
 for b in p.get_text('blocks'):
  if not re.match(r'图\s*'+str(i+1)+r'\n',b[4]):continue
  a=p.get_pixmap(clip=(55,0,540,b[1]),colorspace=f.csGRAY);m=np.frombuffer(a.samples,'uint8').reshape(-1,a.width).min(1)>245;print(i+1,[(u[0],u[-1]) for k,g in itertools.groupby(range(len(m)),lambda x:m[x]) if k and len(u:=list(g))>=10 and u[0]>40]);i+=1
