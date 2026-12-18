import pymupdf as f,re
D=f.open('EV_Beijing_V8.pdf')
for p in list(D)[5:]:
 b=p.get_text('blocks',sort=True); caps=[(round(a[1]),a[4][:15]) for a in b if re.match('图 *[0-9]+\\s',a[4]) and a[0]<130]; print(p.number+1,caps or '', ''.join(p.get_text().split())[-115:])
