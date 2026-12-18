from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path
d=Document();s=d.sections[0];s.page_width=Cm(21);s.page_height=Cm(29.7);s.left_margin=s.right_margin=Cm(2);s.top_margin=s.bottom_margin=Cm(2);s.header_distance=s.footer_distance=Cm(1)
for name,size,color in [('Normal',14,'172B3C'),('Heading 1',17,'083353'),('Header',10,'476679'),('Footer',10,'476679')]:
 st=d.styles[name];st.font.name='Times New Roman';st.font.size=Pt(size);st.font.color.rgb=RGBColor.from_string(color);r=st.element.rPr.rFonts
 for k in list(r.attrib):
  if 'theme' in k.lower():del r.attrib[k]
 r.set(qn('w:eastAsia'),'微软雅黑' if name!='Normal' else '宋体');st.paragraph_format.space_before=Pt(0);st.paragraph_format.space_after=Pt(8);st.paragraph_format.line_spacing=Pt(24)
s.header.paragraphs[0].text='北京公共充电研究     V8                                          逐页解说稿';p=s.footer.paragraphs[0];p.alignment=1;p.add_run('第 ');field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');p._p.append(field);p.add_run(' 页，共 68 页')
lines=Path('.v8speech/text.txt').read_text(encoding='utf-8-sig').strip().splitlines();assert len(lines)==68
for i,l in enumerate(lines,1):
 h,*ps=l.split('|');assert int(h[:2])==i
 p=d.add_heading('',1);p.paragraph_format.page_break_before=i>1;p.add_run(h[:2]+'　').font.color.rgb=RGBColor.from_string('008274');p.add_run(h[3:]);p=d.add_paragraph();p.paragraph_format.line_spacing=1.;p.paragraph_format.space_after=Pt(13);p.alignment=1;p.add_run().add_picture(f'.v8speech/{i}.jpg',width=Cm(16.9))
 for t in ps:
  p=d.add_paragraph(t);p.paragraph_format.first_line_indent=Pt(28);p.alignment=3
  if len(l)>300:p.paragraph_format.line_spacing=Pt(21);p.runs[0].font.size=Pt(13)
d.core_properties.title='北京公共充电研究 V8 逐页解说稿';d.save('汇报材料/北京公共充电研究_V8逐页解说稿.docx')
