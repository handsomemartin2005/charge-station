exec(open('.v8speech/v9.py',encoding='utf-8-sig').read().split('for p in d:')[0])
from PIL import Image
import zipfile
base=Path('汇报材料');out=base/'V9插图概览';out.mkdir(exist_ok=True);book=f.open();figs=[]
labels='研究总体框架 Launch集成预测 双重激励与预约优化 储能调度与合作收益分配 观测与决策尺度 低谷启动与会话占用 共同站点及场所差异 跨日订单与月末截尾 网络组合的分窗效果 春节迁徙与预测误差 影像重建与特征权重 多源需求预警与调配 预警阈值敏感性 冬夏提前24小时预测 相似日修正 分钟记录与小时预报 分钟校正的贡献 新增日期检验 输入时效与误差区间 单站整数需求预测 新站冷启动预测 总量预测与调配收益 预测误差与预约净收益 改约去向与资源价值 电量核查与年度因子 冬夏电价与碳强度 两套电力模型对比 改约引起的电量转移 账单与绿色充电返还 储能节费与增峰风险 电价与投资净现值 节费与减排边界 储能补电时刻 跨路径调度检验 制造排放抵消进度 决策学习与规则对比 碳余量与站周风险 滚动计划的情景检验 站点净收益与碳价 组合收益与追加检验 逐日信号与典型日 同价择时与减排代价 冬夏合计考核 改约排放与滚动预算 制造排放补偿 低谷集中程度检验 整笔兑付与参与条件 碳价与路径复评 合作收益分配 调度规则与估值区间 保本造价与选址'.split();assert len(labels)==51
for k in [10,32,49,57]:figs.append((k,f.Rect(d[k-1].get_image_info()[0]['bbox'])))
for p in list(d)[1:]:
 for _,name,parent,box in p.get_xobjects():
  if parent:continue
  figs.append((p.number+1,(name,f.Rect(box))))
assert len(figs)==51
heads=['研究方法总览','充电需求与春节迁徙','多源预警与小时预测','预测校正与站点调配','预约改约与电力排放','储能节费与减排约束','滚动调度与收益比较','逐小时排放与改约复核','激励结算与投资决策'];files=[];mont=Image.new('RGB',(1260,1050),'#dde5e8')
for j,head in enumerate(heads):
 pg=book.new_page(width=1200,height=870);nav=(.04,.19,.31);teal=(0,.45,.44)
 def text(x,y,s,size=17,c=nav):pg.insert_text((x,y),s,fontname='china-s',fontsize=size,color=c)
 text(29,43,head,27);text(872,40,'北京公共充电研究  V9      %02d / 09'%(j+1),16,teal);pg.draw_line((30,58),(1170,58),color=teal,width=1.6)
 a=0 if not j else 4+(j-1)*6;count=4 if not j else min(6,51-a)
 for ii in range(count):
  n=a+ii;k,r=figs[n];row=ii//2;h=390 if not j else 260;w=575 if count!=5 or ii!=4 else 1150;x=25+(ii%2)*575;y=70+row*h
  pg.draw_rect((x,y,x+w-10,y+27),color=None,fill=(.91,.95,.96));text(x+8,y+20,('方法 %02d'%(n+1) if n<4 else '图 %02d'%(n-3))+'   '+labels[n],16);text(x+w-115,y+19,'PDF 第 %d 页'%k,13,teal);dest=f.Rect(x+7,y+32,x+w-17,y+h-8)
  if n<4:pg.show_pdf_page(dest,d,k-1,clip=r)
  else:
   name,box=r;source=d[k-1];xref=source.get_contents()[0];d.update_stream(xref,('q 1 0 0 1 0 0 cm /'+name+' Do Q').encode());source.set_contents(xref);getattr(book,"ShownPages",{}).clear();pg.show_pdf_page(dest,d,k-1,clip=box*source.transformation_matrix)
book.set_toc([[1,t,i+1] for i,t in enumerate(heads)]);book.save(base/'V9插图概览.pdf',garbage=3,deflate=True)
with zipfile.ZipFile(base/'V9插图概览_PNG.zip','w') as z:
 for i,p in enumerate(book):
  file=out/('%02d_%s.png'%(i+1,heads[i]));pix=p.get_pixmap(matrix=f.Matrix(2.5,2.5));pix.save(str(file));z.write(file,file.name);im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.thumbnail((418,340));mont.paste(im,(i%3*420,i//3*335))
mont.save(str(base/'V9插图概览_预览.jpg'),quality=93)

