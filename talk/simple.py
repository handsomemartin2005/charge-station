from PIL import Image,ImageFont,ImageDraw
im=Image.new('RGB',(3200,1440),'white');d=ImageDraw.Draw(im);s=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="720" viewBox="0 0 1600 720"><rect width="1600" height="720" fill="white"/>'];nav='#18344C';blue='#195b92';teal='#007366';gray='#486174';gold='#995111'
def text(x,y,t,n=24,c=nav,b=0):
 f=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if b else '')+'.ttc',2*n);d.text((2*x,2*y),t,font=f,anchor='mm',fill=c);s.append(f'<text text-anchor="middle" x="{x}" y="{y+n*.36}" font-family="Microsoft YaHei,sans-serif" font-size="{n}" font-weight="{700 if b else 400}" fill="{c}">{t}</text>')
def rect(x,y,w,h,c):
 d.rounded_rectangle((x*2,y*2,2*(x+w),2*(y+h)),24,fill=c);s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{c}"/>')
def line(p,arrow=True,c=gray):
 d.line([(x*2,y*2) for x,y in p],fill=c,width=5);s.append('<polyline points="'+' '.join(f'{x},{y}' for x,y in p)+f'" stroke="{c}" stroke-width="2.5" fill="none"/>');x,y=p[-1];v=p[-2][0]==x
 if arrow:
  q=[(x,y),(x-7,y-13),(x+7,y-13)] if v else [(x,y),(x-13,y-7),(x-13,y+7)];d.polygon([(a*2,b*2) for a,b in q],fill=c);s.append('<polygon points="'+' '.join(f'{a},{b}' for a,b in q)+f'" fill="{c}"/>')
text(800,54,'Launch 多模态充电需求预测模型',40,nav,1)
for x,t in zip([255,726,1115,1450],['三路并行预测','两步自适应融合','分钟级校正','多时距输出']):text(x,145,t,28,nav,1)
for y,t,u in [(205,'多模态预警预测','MIM 预训练、CNN 与 MLP 门控融合'),(355,'稳健加权岭回归（WRR）','用近期残差修正历史基准'),(505,'相似日匹配（SDM）','提取相似日期的启动量变化规律')]:
 rect(35,y,440,116,'#eaf3fa');text(255,y+37,t,26,blue,1);text(255,y+82,u,22,gray)
for y,t,u in [(275,'按预测时距加权','融合预警与回归预测'),(500,'按历史稳定性加权','引入相似日预测')]:
 rect(568,y,316,126,'#ddf3ee');text(726,y+40,t,26,teal,1);text(726,y+87,u,23,gray)
line([(475,263),(522,263),(522,311),(568,311)]);line([(475,413),(522,413),(522,365),(568,365)]);line([(475,563),(568,563)]);line([(726,401),(726,500)]);line([(884,563),(949,563)])
rect(949,205,332,421,'#fff4e5');text(1115,250,'最近 360 分钟记录',25,nav,1);text(1115,292,'按活跃分钟占比选择',22,gray)
for y,t,u in [(365,'稀疏记录','估计记录簇跨整点的概率'),(483,'稠密记录','仅校正下一小时的启动量')]:
 line([(975,y-36),(1255,y-36)],False,'#e9d5b8');text(1115,y,t,25,gold,1);text(1115,y+43,u,23,nav)
text(1115,586,'条件不满足时跳过校正',21,gray);line([(1281,413),(1349,413)]);rect(1349,220,208,389,nav);text(1453,264,'启动笔数',24,'#a4e9df',1)
for i,h in enumerate([1,6,12,24]):text(1453,335+i*75,f'{h} 小时',29,'white',1)
text(800,680,'三路预测共用历史启动序列。预警分支另用遥感、气象、公告和迁徙信息。融合后先调整节假日和近期趋势，再做分钟级校正。',21,gray)
im.save('Launch.png');im.resize((1040,468)).save('talk/thumb.png');open('Launch.svg','w',encoding='utf8').write(''.join(s)+'</svg>')
