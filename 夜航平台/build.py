from pathlib import Path
import json,math,statistics
p=Path(__file__).resolve().parent
def text(name):return (p/name).read_text(encoding='utf-8-sig')
regions=json.loads(text('beijing.geojson'))['features']
geo=json.dumps(regions,ensure_ascii=False,separators=(',',':'))
layout=text('layout.html').replace('<nav class="nav">','<nav class="nav"><button data-view="mapview">北京地图</button>').replace('<section id="overview"','<section id="overview"').replace('<footer class="foot">',text('district.html')+'<footer class="foot">').replace('<p><b>历史回放','<p><b>站点位置估算</b>　使用研究站表与启动订单。候选原点换算：经度 (x+0.5)/(111 cos40°)，纬度 (y+0.5)/111，叠加 DataV 区界。严格模式要求整个网格向外扩展 750 米后仍在同一区。默认模式按网格中心确定所属区。地图默认按网格中心估算，严格模式单列区界附近的订单。站网图按 4 公里格汇总。</p><p><b>模拟条件</b>　按权重将所选区部分充电开始次数分配到多个转入区，可选全天逐时或仅 23 点。时间错峰模式仅将本区 23 点充电开始次数提前至 22 点。流线仅示意转移方向，未考虑容量和出行意愿。红色表示接近该区当日启动峰值。</p><p><b>历史回放')
app=text('app.js').replace("$('.axis')","$('#overview .axis')").replace('function navigate(v){view=v;',"function navigate(v){stopMap();view=v;").replace("if(v==='overview'){resize();chart();wake()}","if(v==='overview'){resize();chart();wake()}else if(v==='mapview'){syncMap();}").replace("date=$('#date').value;","date=$('#date').value;")
app+='\nconst regions='+geo+';const geoDB='+text('district.json')+';\n'+text('district.js')
from station_catalog import add_catalog
layout,app=add_catalog(layout,app,regions)
layout=layout.replace('<footer class="foot">',text('studio.html')+'<footer class="foot">',1)
app+='\n'+text('studio.js')
layout=layout.replace('<button data-view="policies">','<button data-view="lab">需求预测与策略优化</button><button data-view="policies">',1).replace('<footer class="foot">',text('experiments.html')+'<footer class="foot">',1)
layout=layout.replace('<span class="status">','<button id="showStory">▶ 案例演示</button><span class="status">',1).replace('<footer class="foot">',text('story.html')+'<footer class="foot">',1)
lab=text('experiments.js').replace('LABDATA',text('experiment.json'),1).rstrip()
assert lab.endswith('})();')
app+='\n'+lab[:-5]+'\n'+text('story.js')+'\n})();'
layout=layout.replace('<main class="wrap">','<main class="wrap">'+text('home.html'),1)
start=layout.index('<nav class="nav">');end=layout.index('</nav>',start)
layout=layout[:start]+'<nav class="nav">'+''.join(f'<button data-view="{key}">{name}</button>' for key,name in [('overview','运行总览'),('mapview','充电地图'),('stationAtlas','站点分布'),('flow','数据处理'),('lab','需求预测'),('strategy','策略优化'),('policies','政策评估')])+layout[end:]
app=app.replace("'use strict';","'use strict';\nlet homeCells;",1)+'\n'+text('home.js')
result=layout.replace('__CODE__',app).replace('__DATA__',text('daily.json'))
(p/'index.html').write_text(result,encoding='utf-8')
(p/'demo.html').write_text(result.replace('<body>','<body data-demo>',1),encoding='utf-8')
