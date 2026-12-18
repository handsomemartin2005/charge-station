import pymupdf as f,re
D=f.open('EV_Beijing_V8.pdf');
for p in D:
 if p.number<5:continue
 for b in p.get_text('blocks'):
  if re.match(r'图\s*\d+\s',b[4]):print(p.number+1,round(b[1]),b[4][:24].replace('\n',''),''.join(str((round(a[1]),round(a[3]))) for a in p.get_text('blocks') if a[3]<b[1]+1 and len(a[4])>45)[-34:])
