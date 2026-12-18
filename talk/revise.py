import pymupdf as f,zipfile,re,xml.etree.ElementTree as E,io
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image,ImageDraw,ImageFont
root=Path('汇报材料'); D=f.open('EV_Beijing_V8.pdf');toc=D.get_toc();W,H=D[0].rect.width,D[0].rect.height
for name,path in [('S','simsun.ttc'),('B','simhei.ttf')]:pm.registerFont(TTFont(name,'C:/Windows/Fonts/'+path))
buf=io.BytesIO();c=Canvas(buf,pagesize=(W,H));nav='#142d40';teal='#105f61'
def txt(x,y,t,k=12,b=False,col='#101010',a='left'):
 c.setFont('B' if b else 'S',k);c.setFillColor(col);getattr(c,{'left':'drawString','mid':'drawCentredString','right':'drawRightString'}[a])(x,H-y,t)
def rule(y):c.setStrokeColor(teal);c.setLineWidth(.65);c.line(78,H-y,W-78,H-y)
def para(y,t,k=12,lead=21):
 t='　　'+t.strip();l='';lines=[]
 for w in re.findall(r'[A-Za-z0-9]+(?:[.,\-][A-Za-z0-9]+)*%?|.',t):
  if pm.stringWidth(l+w,'S',k)>W-156 and w not in '，。％、：）”】？':lines.append(l);l=''
  l+=w
 lines.append(l)
 for i,l in enumerate(lines):
  ob=c.beginText(78,H-y);ob.setFont('S',k);ob.setFillColor('#121212');gap=(W-156-pm.stringWidth(l,'S',k))/max(1,len(l)-1);ob.setCharSpace(gap if i<len(lines)-1 and gap<.8 else 0);ob.textOut(l);ob.setCharSpace(0);c.drawText(ob);y+=lead
 return y+5
def title(x,t):txt(78,58,x,10,True,teal);rule(71);txt(W/2,110,t,17,True,nav,'mid')
def end(n,y):print(n,y);assert y<790;txt(W/2,797,str(n),10,False,nav,'mid');c.showPage()
a=[''.join(p.itertext()).replace('**','').strip() for p in E.fromstring(zipfile.ZipFile(root/'摘要.docx').read('word/document.xml'))[0]]
a[2]=a[2].replace('多模态自适应集成预测模型。','多模态自适应集成预测模型（Launch）。').replace('正态分布相位估计','记录簇相位拟合与高斯概率估计');a[4]=a[4].replace('相同预算及历史信息条件下','在相同七晚信息和预算下，由按连续期望选价改为逐笔重选后').replace('低至','为').replace('仅为','为');a[4]=a[4].replace('将整笔兑付约束前置于优惠报价决策后，在相同七晚信息和预算下，由按连续期望选价改为逐笔重选后的预计','固定七晚信息和预算，将整笔兑付约束纳入报价后，预计');a[1]=a[1].replace('加剧了局部充电','可能加剧局部充电');a[5]='预测误差与预约净收益并不总是同向变化。7月下旬，简化日历模型比联合预警少错0.922个百分点，却少获得14.45笔等值的调配收益。已有设备的协作价值同样取决于比较基准。若单站可以自行跨周抵消，跨站协作只多省77.47元，若还要求任何子联盟均不能靠退出获利，最弱站点的增益上限仅为0.024元。站方应在投资前分别核查跨季负荷、参与条件与建设成本。五条路径属于同一电力模型的模拟情景，研究结果不能直接用于认定实际减排量。'
txt(W/2,68,'低价是否等于低碳？',20,True,nav,'mid');txt(W/2,98,'北京公共充电的错峰激励、储能清算与投资边界',15,True,nav,'mid');rule(119);txt(W/2,151,'摘　要',16,True,nav,'mid');y=182
for t in a[1:4]:y=para(y,t,11.5,19)
end('I',y);title('北京公共充电的错峰激励、储能清算与投资边界','摘要（续）');y=146
for t in a[4:6]:y=para(y,t,12,22)
y+=13;rule(y);txt(78,y+28,'关键词',12,True,teal);txt(133,y+28,'多模态时序预测　自监督学习　需求响应　双重价格激励',11);txt(133,y+51,'随机动态规划　合作博弈　储能调度　投资边界',11);end('II',y+60)
figs=[(7,'11964','研究框架与评价指标','图中曲线为方法示意。预约按启动笔数计量，储能按小时电量核算。两类决策使用不同基准，节约额不可直接相加。'),(28,'185af','Launch 多模态自适应集成预测模型','MIM-CNN-MLP-WRR-SDM 为 Launch 的方法简称。掩码图像建模（MIM）用于预训练卷积神经网络（CNN）。多层感知机（MLP）编码时序。','稳健加权岭回归（WRR）与相似日匹配（SDM）独立读取历史序列，按式（6）与预警预测融合。式（7）至（9）分别处理稀疏和稠密记录。'),(44,'743cc','双重价格激励与整数预约优化','北京样本在 23 时由平段转入谷段。K 为预约管理阈值，接收时段仍可能新增拥挤。D 表示车主时间成本，券款在三方之间转移。','第八节采用连续近似，第十六节按随机申请顺序逐笔核查名额及两项预算。三方总剩余按净缓解价值扣除车主时间成本计算。'),(51,'97f48','多情景储能调度与合作收益分配','每柜额定功率 100 kW，容量 215 kWh，往返效率 90%。站群示意不按站点数量等比例绘制。','第十五节复核逐时电力情景，第十七节区分跨站与跨周抵消，第十八节在既定设备选型下计算保本造价。')]
def num(n):return n-5+sum(j[0]<n for j in figs)+2*(n>85)
for i,(after,key,name,*caps) in enumerate(figs,1):
 c.setPageSize((H,W));im=Image.open(next(root.glob('*_'+key+'*.jpeg'))).convert('RGB');w,h=im.size;dr=ImageDraw.Draw(im)
 def erase(a,b,x,y):dr.rectangle((a*w/2048,b*w/2048,x*w/2048,y*w/2048),'white')
 if i==2:
  for x in (48,786,1375,1740):erase(x,171,x+95,199)
 if i in [3,4]:
  def fix(x,y,x2,y2,t,size):
   erase(x,y,x2,y2);dr.text(((x+x2)*w/4096,(y+y2)*w/4096),t,fill='black',anchor='mm',font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',round(size*w/2048)))
 if i==3:
  fix(87,783,206,818,'平段电价',16);fix(219,844,468,939,'平段与谷段电价差',18);fix(1057,1000,1493,1021,'q 为单位缓解价值，R 为净缓解量，D 为车主时间成本',15);fix(550,967,761,999,'申请概率随补偿提高',16);fix(805,954,994,1041,'时间成本服从均匀分布',15)
 if i==4:
  def cell(x,y,t):
   erase(x-81,y-15,x+81,y+40);dr.text((x*w/2048,(y+9)*w/2048),t,fill='black',anchor='mm',font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',24))
  fix(1817,650,1979,732,'跨站合作',21);fix(1648,738,1810,821,'跨季合作',21)
 im=im.crop((0,int(w*[0,195,119,151,166][i]/2048),w,h));file=f'talk/plate{i}.jpg';im.save(file,quality=96,subsampling=0);c.setFillColor(nav);c.setFont('B',15);c.drawString(30,W-32,f'方法图 {i}　{name}');c.setStrokeColor(teal);c.line(30,W-43,H-30,W-43);c.drawImage(file,17,90,H-34,W-143,preserveAspectRatio=True,anchor='c');c.setFont('S',10.4)
 for j,cap in enumerate(caps):
  cap=cap.replace('Dₜ','D(t)');assert pm.stringWidth(cap,'S',10.4)<H-56;c.drawString(30,65-j*18,cap)
 c.setFont('S',10);c.drawCentredString(H/2,19,str(num(after)+1));c.showPage()
c.setPageSize((W,H));title('经济学分析　Ⅰ','错峰激励、储能清算与投资的比较基准');y=154
for sub,t in [('从车主的选择看接入压力','如果一座充电站从23时开始打折，单个车主晚到十分钟可以节省电费。许多车主一起等待降价时，接入压力就会集中到谷段起点。现场实验表明，分时电价可能形成新的集中负荷，补贴也可以改变充电时刻[30,31]。中国公共快充的结算方式还会影响价格信号的传递[1]。'),('从预约请求看服务改善','北京订单只记录成功启动，缺少排队、拒单和放弃记录。第十六节先检验紧邻两个刻钟的等量转移能否解释启动集中，再以不发券为参照，扣除接收段新增超额和车主时间成本。平台、站方和车主之间的券款在汇总时相互抵消，但每一方能否承担支出仍需单独检验。'),('从站点退出看合作价值','对已有设备，购电节约以无储能为基准。对参加联合调度的站点，比较对象则是退出后能独立实现的收益。第十七节沿用价格与数量工具的比较思路[32]，在相同减排要求下核对购电差额，并检查同价下所有并列最优响应。借助线性生产博弈的对偶分配方法[33]，可进一步检验一个站点或一组站点另行合作是否有利。'),('从投资前的信息看新增设备','若允许单站跨周抵消，站群能分配的新增收益会缩小。即使合作让每个现有站点受益，新建项目仍需覆盖设备、安装和运维成本。第十八节分别用投资前可见的一个冬周与事后可见的冬夏两周选站，比较信息差异如何改变十年净现值。')]:
 txt(78,y,sub,13,True,teal);y=para(y+25,t,11.8,19.5)+10
end(85,y);title('经济学分析　Ⅱ','预测误差如何影响预约净收益');y=para(151,'一笔订单只记录一次启动，但设备占用可能跨过多个小时。以22时55分至23时25分的会话为例，按时间均摊时，前一小时计入六分之一电量，后一小时计入其余五分之六。改约移动整段会话，储能仅改变购电时刻。两种方案同时实施时，需按改约后的负荷重算储能调度。')
y=para(y,'九个窗口有1,158个起报时点和4,632组预测。每个窗口、每个时距分别计算绝对误差之和占实际启动总量的比例，再对36个结果等权平均。下表将主方法、简化日历与同校正对照放在一起比较。',12,20);y+=18;txt(W/2,y,'经济学附表 1　九窗启动量预测误差（WAPE，%）',11.5,True,nav,'mid');y+=15;rule(y)
for i,r in enumerate(['预测方案|1小时|6小时|12小时|24小时|平均','标记预警|9.874|11.941|12.740|14.138|12.173','同校正对照最低值|8.035|11.346|12.556|14.126|11.617','主方法 Launch|7.583|11.001|12.172|13.540|11.074','简化日历|7.512|10.960|12.128|13.402|11.001']):
 y+=21
 for j,(x,t) in enumerate(zip([83,242,308,375,443,512],r.split('|'))):txt(x,y,t,10.8,i==0,nav,'right' if j else 'left')
 if i==0:rule(y+6)
rule(y+8);y+=29;txt(78,y,'注　同校正对照按各项指标分别取32组预测的最低值，各项可能来自不同模型。',10);y=para(y+33,'简化日历保留迁徙、节日和分钟信息，去掉周末切换与近期漂移两项修正。在含消融与同信息校正的110列中，它在四个时距的误差均最低。但在两个月30日的追加检验中，平均误差为12.850%，高于校正等权组合的11.202%。',12,20);y=para(y,'将14组预报分别代入相同的十组预约分配规则，在两月末窗共回放16,240次。7月下旬，简化日历相对联合预警的误差低0.922个百分点，净收益却少14.45笔等值。按24小时区块配对重抽，两项差异的95%区间分别为[-1.334, -0.495]与[-25.664, -5.435]。',12,20);y=para(y,'误差考察全部目标小时，经营价值只来自有效的名额转移。下节将计量单位从笔等值换成元，进一步检验逐笔兑付时的车主时间成本和两方出资条件。',12,20);end(86,y);c.save();Path('talk/newparts.pdf').write_bytes(buf.getvalue())

parts=f.open('talk/newparts.pdf');navbuf=io.BytesIO();c=Canvas(navbuf,pagesize=(W,H));title('研究索引','方法图与经济学分析');links=[];y=158
for hd,entries in [('方法图目录',[(f'方法图 {i}　{g[2]}',num(g[0])+1) for i,g in enumerate(figs,1)]),('经济学分析', [('比较基准与参与条件',85),('预测误差与预约净收益（含经济学附表 1）',86)]+[(t,num(n)) for l,t,n in toc if l==1 and 86<=n<=104])]:
 txt(78,y,hd,14,True,teal);y+=34
 for t,n in entries:
  txt(80,y,t,12);txt(W-80,y,str(n),12,False,nav,'right');links.append((y,n));y+=28
 y+=18
y=para(y,'本文按决策发生的先后组织分析。第三至第五节讨论平台能够预见的启动量，第六至第九节考察预约名额和优惠券，第十至第十五节讨论站内储能。经济学分析将这些实验放在相同的预算、退出权和投资信息下比较。');y=para(y,'图中示意曲线用于说明方法。改约福利采用第十六节的整笔兑现结果，储能排放采用第十五节起的逐小时模拟路径。经济学分析沿用全文的公式、图表及文献编号。');end('VII',y);c.save();ix=f.open(stream=navbuf.getvalue(),filetype='pdf')
rom=['I','II','III','IV','V','VI','VII'];dest=lambda n:1 if n==1 else n+1 if n<=5 else num(n)+7
for n in range(2,107):
 p=D[n-1];updates=[]
 if n<=5:
  ws=[w for w in p.get_text('words') if w[2]>504 and (w[4].isdigit() or w[4] in ('I','IV'))];assert len(ws)==len(p.get_links());
  for w in ws:
   old=w[4];new=str(num(int(old)+5)) if old.isdigit() else ('V' if old=='IV' else old)
   if old!=new:updates.append((f.Rect(*w[:4]),new,9.7,505.4))
 footer=next(w for w in p.get_text('words') if w[1]>785);old=footer[4];new=rom[n] if n<=5 else str(num(n));
 if new!=old:updates.append((f.Rect(*footer[:4]),new,9,None))
 for r,t,k,edge in updates:p.add_redact_annot(f.Rect(r.x0+.1,r.y0+2,r.x1,r.y1-2),fill=None)
 if updates:
  p.apply_redactions(images=0,graphics=0)
  for r,t,k,edge in updates:
   width=f.get_text_length(t,fontname='tiro',fontsize=k);p.insert_text((edge-width if edge else (W-width)/2,r.y1-1.9),t,fontsize=k,fontname='tiro')
D[0].set_contents(D.get_new_xref()) if False else None
p=D[0]
for link in p.get_links():p.delete_link(link)
p.clean_contents();D.update_stream(p.get_contents()[0],b'');p.show_pdf_page(p.rect,parts,0)
for j,g in reversed(list(enumerate(figs))+[(4,(85,))]):D.insert_pdf(parts,from_page=2+j,to_page=2+j+(j==4),start_at=g[0])
D.insert_pdf(ix,start_at=5);D.insert_pdf(parts,from_page=1,to_page=1,start_at=1);D.set_page_labels([{'startpage':0,'style':'R','firstpagenum':1},{'startpage':7,'style':'D','firstpagenum':1}]);nt=[[l,t,dest(n)] for l,t,n in toc]+[[1,'方法图与经济学分析索引',7]]+[[2 if i<4 else 1,t,n+7] for i,(yy,n) in enumerate(links[:6]) for t in [f'方法图 {i+1}　{figs[i][2]}' if i<4 else ['经济学分析　比较基准与参与条件','经济学分析　预测误差与预约净收益'][i-4]]];nt.sort(key=lambda x:x[2]);D.set_toc(nt,collapse=1)
for yy,n in links:D[6].insert_link({'kind':1,'from':f.Rect(78,yy-15,520,yy+6),'page':n+6,'to':f.Point(0,0)})
for i in [2,5]:
 p=D[i];p.insert_font(fontname='sh',fontfile='C:/Windows/Fonts/simhei.ttf');p.insert_text((90,777 if i==2 else 744),'方法图与经济学分析索引',fontname='sh',fontsize=9.5);p.insert_text((490,777 if i==2 else 744),'VII',fontname='tiro',fontsize=10);p.insert_link({'kind':1,'from':f.Rect(89,764 if i==2 else 731,507,780 if i==2 else 747),'page':6,'to':f.Point(0,0)})
D.set_metadata(dict(D.metadata,title='低价是否等于低碳？北京公共充电的错峰激励、储能清算与投资边界',subject='V9 完整研究报告与经济学分析'));D.subset_fonts();fn='EV_Beijing_V9_完整研究论文.pdf';D.save(fn,garbage=3,deflate=True);out=f.open(fn);print(len(out),[x for x in out.get_toc() if x[0]==1]);print([(i+1,len(out[i].get_links())) for i in range(2,7)]);print([x.get('page') for x in out[3].get_links()[-6:]])
imgs=Image.new('RGB',(1200,1150),'#dddddd');
for i,j in enumerate([0,1,2,6,91,92,9,32,49,57]):
 p=out[j];sc=294/W if i<6 else 440/H;pix=p.get_pixmap(matrix=f.Matrix(sc,sc));im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);imgs.paste(im,((i%4)*300,i//4*425) if i<6 else (600+(i-6)%2*300,430+(i-6)//2*210));
imgs.save('talk/v9.jpg')


