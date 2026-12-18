from pathlib import Path
import json,math,statistics
p=Path(__file__).resolve().parent
def text(name):return (p/name).read_text(encoding='utf-8-sig')
regions=json.loads(text('beijing.geojson'))['features']
geo=json.dumps(regions,ensure_ascii=False,separators=(',',':'))
layout=text('layout.html').replace('<nav class="nav">','<nav class="nav"><button data-view="mapview">北京地图</button>').replace('<section id="overview"','<section id="overview"').replace('<footer class="foot">',text('district.html')+'<footer class="foot">').replace('<p><b>历史回放','<p><b>空间归区为估算</b>　使用研究站表与启动订单。发布方网格原点尚未确认。候选换算：经度 (x+0.5)/(111 cos40°)，纬度 (y+0.5)/111，叠加 DataV 区界。保守法要求整格外扩 750 米后仍在同一区，中心法按格心判区。偏移和边界误差仍可能存在；站网圆点表示 4 公里格的估算分布。两种口径均保留未归区，不能当作官方区级统计。</p><p><b>推演假设</b>　将所选区 23 点的部分启动量移往相邻区或提前至本区 22 点，比例由用户给定。流线仅示意转移方向，未考虑容量和出行意愿。红色表示接近该区当日启动峰值，不代表排队。</p><p><b>历史回放')
app=text('app.js').replace("$('.axis')","$('#overview .axis')").replace('function navigate(v){view=v;',"function navigate(v){stopMap();view=v;").replace("if(v==='overview'){resize();chart();wake()}","if(v==='overview'){resize();chart();wake()}else if(v==='mapview'){syncMap();}").replace("date=$('#date').value;","date=$('#date').value;")
app+='\nconst regions='+geo+';const geoDB='+text('district.json')+';\n'+text('district.js')
from station_catalog import add_catalog
layout,app=add_catalog(layout,app,regions)
(p/'index.html').write_text(layout.replace('__CODE__',app).replace('__DATA__',text('daily.json')),encoding='utf-8')
