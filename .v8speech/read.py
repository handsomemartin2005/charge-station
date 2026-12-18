import zipfile,glob,xml.etree.ElementTree as E,posixpath,json
z=zipfile.ZipFile(glob.glob('汇报材料/北*V8*图.pptx')[0]);read=lambda f:E.fromstring(z.read(f));rels=lambda f:{x.get('Id'):posixpath.normpath(posixpath.join(posixpath.dirname(f),x.get('Target'))) for x in read(posixpath.join(posixpath.dirname(f),'_rels',posixpath.basename(f)+'.rels'))};p='ppt/presentation.xml';a=[]
for i,x in enumerate(read(p).findall('.//{*}sldId'),1):
 f=rels(p)[list(x.attrib.values())[-1]];t=' '.join(n.text or '' for n in read(f).iter('{http://schemas.openxmlformats.org/drawingml/2006/main}t'));a.append(t);print(i,t[:260]);
 if len(t)<65:
  from PIL import Image
  import io
  for m in rels(f).values():
   if '/media/' in m:
    im=Image.open(io.BytesIO(z.read(m)));im.thumbnail((900,550));im.save('.v8speech/%s.png'%i)
json.dump(a,open('.v8speech/slides.json','w'))
