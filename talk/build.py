from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR,MSO_AUTO_SIZE
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
from PIL import Image
from pathlib import Path
import re,unicodedata,os
os.chdir(Path(__file__).parent)
P=Presentation();P.slide_width=Pt(960);P.slide_height=Pt(540)
nav='112E46';teal='007568';body='213F52';gray='526B79';white='FFFFFF';rgb=RGBColor.from_string
F='Microsoft YaHei';L=PP_ALIGN.LEFT;R=PP_ALIGN.RIGHT;C=PP_ALIGN.CENTER
rows=Path('pages.txt').read_text(encoding='utf-8-sig').replace('多赚12.18','多出12.18').replace('每笔缓解最低价值','金额门槛').replace('折旧与制造参照','衰减与制造参照').replace('王等 Figshare','Wang 等 Figshare').replace('若删除跨日订单，全部站的比值降到','对全部站删除跨日订单后，比值为').splitlines()
def units(t):return sum(1 if ord(x)>255 else .57 for x in t)
def formatp(p,t,fs,clr,bold=False,al=L,space=1.14):
 p.alignment=al;p.line_spacing=space;p.space_after=Pt(0);p.space_before=Pt(0);r=p.add_run();r.text=t;ft=r.font;ft.name=F;ft.size=Pt(fs);ft.bold=bold;ft.color.rgb=rgb(clr);pr=r._r.get_or_add_rPr();ea=OxmlElement('a:ea');ea.set('typeface',F);pr.append(ea);pr.set('lang','zh-CN')
def text(x,y,w,h,t,fs,clr=nav,b=False,al=L,sp=1.13):
 sh=s.shapes.add_textbox(*map(Pt,(x,y,w,h)));tf=sh.text_frame;tf.auto_size=MSO_AUTO_SIZE.NONE;tf.word_wrap=True;tf.vertical_anchor=MSO_ANCHOR.MIDDLE;tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
 for i,k in enumerate(t.split('\n')):formatp(tf.add_paragraph() if i else tf.paragraphs[0],k,fs,clr,b,al,sp)
def pic(i,x,y,w,h):
 path=f'f{i}.png';a,b=Image.open(path).size;z=min(w/a,h/b);s.shapes.add_picture(path,*map(Pt,(x+(w-z*a)/2,y+(h-z*b)/2,a*z,b*z)))
def table(data):
 d=[a.split(',') for a in data.split('/')];n=len(d);m=len(d[0]);assert all(len(a)==m for a in d);lens=[max(units(r[j]) for r in d) for j in range(m)];w=[max(5.4,x)**.78 for x in lens];w=[872*x/sum(w) for x in w];height=min(313,59*n);y=156+(313-height)/2;tb=s.shapes.add_table(n,m,*map(Pt,(44,y,872,height))).table
 for j,v in enumerate(w):tb.columns[j].width=Pt(v)
 for i,row in enumerate(d):
  tb.rows[i].height=Pt(37 if not i else (height-37)/(n-1))
  for j,t in enumerate(row):
   c=tb.cell(i,j);c.fill.solid();c.fill.fore_color.rgb=rgb(nav if not i else 'E1F3EF' if i==n-1 and m>3 else 'F0F5F7' if i%2 else 'FAFCFC');c.vertical_anchor=MSO_ANCHOR.MIDDLE;c.margin_top=c.margin_bottom=Pt(1);c.margin_left=c.margin_right=Pt(7);c.text_frame.word_wrap=True
   size=min(15 if n>6 else 16, (w[j]-15)/max(1,units(t))*(1 if not i or m>4 else 1.92));size=max(12.0,size);formatp(c.text_frame.paragraphs[0],t,size,white if not i else teal if not j else body,not i or not j,L if j==0 or m==3 else C,1.02)
notes=[]
for k,line in enumerate(rows,1):
 a=line.split('|');sec,g,title,hd,detail,note,pg=a[:7];s=P.slides.add_slide(P.slide_layouts[6]);isfig=g not in ('T','0');ref='V8 完整论文    PDF 第 '+pg.replace(' 表',' 页    表')+(' 页' if ' 表' not in pg else '')+('    原图 '+g if isfig else '')
 if k==1:
  s.background.fill.solid();s.background.fill.fore_color.rgb=rgb(nav);text(56,52,840,28,'北京公共充电研究     /     2024—2025 年平台样本',16,'75DAC2',True);text(54,137,870,128,'北京公共充电的低谷拥挤\n与储能调度',43,white,True);text(56,294,820,47,hd,25,'A7E8D9');text(56,435,820,45,'826.2 万笔启动记录    ·    9 个预测窗口    ·    16 座储能样本站',17,white)
 else:
  text(44,15,520,22,sec,13,teal,True);text(614,15,302,22,'北京公共充电研究    /    V8',11,gray,False,R);text(43,43,875,47,title,min(26.5,856/units(title)),nav,True)
  if g=='T':text(44,94,872,50,hd,16,body);table(detail)
  else:
   h2,d2=a[7:9];ar=Image.open(f'f{g}.png').size;ratio=ar[0]/ar[1]
   if ratio>2.32:
    pic(g,53,103,854,235)
    for x,u,v in [(44,hd,detail),(493,h2,d2)]:text(x,349,420,35,u,min(17.5,405/units(u)),teal,True);text(x,385,421,96,v,15.6,body,sp=1.16)
   else:
    pic(g,42,111,546,358)
    for y,u,v in [(112,hd,detail),(299,h2,d2)]:text(612,y,307,38,u,min(17.5,294/units(u)),teal,True);text(612,y+39,305,125,v,15.7,body,sp=1.17)
  text(44,501,800,22,ref,10.8,gray);text(829,500,87,22,f'{k:02d} / {len(rows)}',11,teal,True,R)
 script=(detail if k==1 else (hd+'。' if g=='T' and not hd.endswith('。') else hd) if not isfig else detail+'\n'+a[8])+'\n\n'+note+'\n\n'+ref;s.notes_slide.notes_text_frame.text=script;notes.append(f'## {k:02d}　{title}\n\n'+script+'\n')
P.save('../北京公共充电研究_V8完整汇报.pptx');Path('../北京公共充电研究_逐页讲稿.md').write_text('\n'.join(notes),encoding='utf-8-sig')
