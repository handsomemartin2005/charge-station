from pathlib import Path
from zipfile import ZipFile
from copy import copy
from lxml import etree as E
src=next(Path('汇报材料').glob('北*逐页演讲备注.pptx'));out=src.with_name('北京公共充电研究_V8含演讲备注_补充冬夏选样依据.pptx');s='ppt/slides/slide5.xml';n='ppt/notesSlides/notesSlide5.xml'
with ZipFile(src) as z,ZipFile(out,'x') as w:
 for i in z.infolist():
  data=z.read(i)
  if i.filename in [s,n]:
   root=E.fromstring(data);t=list(root.iter('{*}t'))
   if i.filename==s:
    assert '站号不互通' in t[3].text
    t[3].text='Wang 等仅公开2025年1月和7月订单，供比较北京冬夏充电需求与分时电价条件。'
   else:
    t[0].text='为什么2025年只分析1月和7月？Wang等人在Figshare上公开的北京充电订单只覆盖这两个月。原作者选择1月和7月，分别观察北京冬季和夏季的充电需求。两个季节的尖峰电价时段不同，但夜间低谷都从晚上十一点开始。这就给了我们一个共同的比较时点，可以检验十一点后集中启动的现象在冬夏是否都会出现。'
    t[1].text='在这两个月里，为了减少跨月订单记录不完整的影响，我们按启动时间统一保留每月2日至29日。这样每段都是连续四周，周一到周日各出现四次。再加上赵等人提供的2024年冬季独立样本，三个时段共87天，约826万笔启动记录。'
    p=t[1].getparent().getparent();q=copy(p);next(q.iter('{*}t')).text='需要注意的是，1月还受到春节出行的影响，两个年份的站号也无法直接匹配。我们用这些样本比较冬夏两个时段的充电规律，不能把差异全部归因于气温或电价，也不能据此推算全年趋势。';p.addnext(q)
   data=E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True)
  w.writestr(copy(i),data)
with ZipFile(src) as z,ZipFile(out) as w:
 assert w.testzip()==None and {x for x in z.namelist() if z.read(x)!=w.read(x)}=={s,n};assert len(list(E.fromstring(w.read(n)).iter('{*}t')))==3
