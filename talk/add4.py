from pathlib import Path
from pptx import Presentation
from pptx.util import Pt
from PIL import Image
import os,copy
root=Path('汇报材料');p=Presentation(root/'北京公共充电研究_V8完整汇报.pptx');slides=p.slides;old=list(slides);out=root/'北京公共充电研究_V8完整汇报_含四张方法图.pptx';temp=Path(os.environ['TEMP']);pics={}
for pos,key,title,note in [(4,'2fddd958','总体研究框架','从左向右看，订单与外部信息先用于预测每小时启动笔数。平台据此分配预约，站方另按会话电量重构小时负荷，优化储能购电。右侧曲线用来说明评价指标，具体结果见后续回测。'),(19,'06f069a9','Launch 多模态自适应集成预测','预警分支融合时序、遥感、文本和气象特征，并结合迁徙信号。稳健岭回归与相似日匹配分别从历史序列独立预测。先融合预警和回归，再引入相似日，最后按分钟记录疏密校正。图中四个百分数只表示版面分栏占比。'),(29,'139174d4','双重价格激励与整数预约优化','北京样本在23时由平段进入谷段。供电侧和站方分别出资，平台逐单核查名额和两项预算。车主时间成本记为D_t，券款属于三方内部转移。先讲连续近似，第16节再看整笔兑现的影响。'),(37,'1a0c97ee','储能调度与合作收益分配','先看站内电量守恒和限峰条件，再比较预知负荷与逐日滚动调度。16站26柜共用五条电力路径做复核。合作评价分别考察同站跨季、同季跨站及联合考核，最后用十年现金流判断投资门槛。')]:
 f=next(temp.glob('codex-clipboard-'+key+'*.jpg'));pics[pos]=f;w,h=Image.open(f).size;z=min(p.slide_width/w,Pt(513)/h);s=slides.add_slide(p.slide_layouts[6]);pic=s.shapes.add_picture(str(f),int((p.slide_width-w*z)/2),int((Pt(513)-h*z)/2),int(w*z),int(h*z));pic.name=title;s.notes_slide.notes_text_frame.text=title+'\n\n'+note
 for j,txt in enumerate(['方法示意图    '+title,f'{pos:02d} / 68']):
  el=copy.deepcopy(old[2].shapes[j-2]._element);s.shapes._spTree.insert_element_before(el,'p:extLst');sh=s.shapes[-1];sh.top=Pt(514);sh.text_frame.paragraphs[0].runs[0].text=txt
 ids=slides._sldIdLst;ids.insert(pos-1,ids[-1])
for i,s in enumerate(slides,1):
 if i>1 and i not in pics:s.shapes[-1].text_frame.paragraphs[0].runs[0].text=f'{i:02d} / 68'
p.save(out);q=Presentation(out);assert len(q.slides)==68;assert all(s.notes_slide.notes_text_frame.text for s in q.slides);assert all(q.slides[i-1].shapes[0].image.blob==f.read_bytes() for i,f in pics.items());assert all(s.shapes[-1].text==f'{i:02d} / 68' for i,s in enumerate(q.slides,1) if i>1);print('verified')
