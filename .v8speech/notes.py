from pathlib import Path
from docx import Document
from zipfile import ZipFile
from lxml import etree as E
import posixpath as pos,json
base=Path('汇报材料');src=next(base.glob('北*V8*图.pptx'));out=src.with_name(src.stem+'_含逐页演讲备注.pptx');pages=[]
for p in Document(next(base.glob('北*V8逐页解说稿.docx'))).paragraphs:
 if p.style.name=='Heading 1':
  pages.append([]);assert int(p.text[:2])==len(pages)
 elif p.text.strip():pages[-1].append(p.text)
assert len(pages)==68 and all(pages)
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def rels(z,f):
 d,b=pos.split(f);return {n.get('Id'):pos.normpath(pos.join(d,n.get('Target'))).lstrip('/') for n in E.fromstring(z.read(pos.join(d,'_rels',b+'.rels'))) if n.get('TargetMode')!='External'}
def body(x):return x.xpath('//p:sp[p:nvSpPr/p:nvPr/p:ph[@type="body"]]/p:txBody',namespaces=ns)[0]
with ZipFile(src) as z:
 f='ppt/presentation.xml';r=rels(z,f);slides=[r[n.get('{'+ns['r']+'}id')] for n in E.fromstring(z.read(f)).findall('.//p:sldId',ns)];assert len(slides)==68
 notes={};a='{'+ns['a']+'}';ref=json.load(open('.v8speech/slides.json'))
 for i,s in enumerate(slides):
  assert ' '.join(n.text or '' for n in E.fromstring(z.read(s)).iter(a+'t'))==ref[i]
  n,=[v for v in rels(z,s).values() if v.startswith('ppt/notesSlides/')];x=E.fromstring(z.read(n));b=body(x)
  for p in b.findall(a+'p'):b.remove(p)
  for t in pages[i]:E.SubElement(E.SubElement(E.SubElement(b,a+'p'),a+'r'),a+'t').text=t
  notes[n]=E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)
 assert len(notes)==68
 with ZipFile(out,'x') as w:
  for m in z.infolist():w.writestr(m,notes[m.filename] if m.filename in notes else z.read(m))
 with ZipFile(out) as w:
  assert w.testzip() is None and w.namelist()==z.namelist()
  assert all(z.read(m)==w.read(m) for m in w.namelist() if m not in notes)
  for n,ps in zip(notes,pages):assert body(E.fromstring(w.read(n))).xpath('.//a:t/text()',namespaces=ns)==ps
print('Verified 68 speaker notes, all other parts identical')
