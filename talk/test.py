exec(open('talk/crop.py',encoding='utf-8-sig').read().split('i=0')[0])
i=0
for p in D:
 for b in p.get_text('blocks'):
  if not re.match(r'图\s*'+str(i+1)+r'\n',b[4]):continue
  print(i+1,[(int(a[3]),a[4][:7].strip()) for a in p.get_text('blocks') if a[3]<b[1] and a[1]>tops[i]-10 and a[0]<131 and (a[2]-a[0]>300 or a[4].startswith(('表','（'))) ][-6:]);i+=1
