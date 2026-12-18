from pathlib import Path
import json,math,statistics
p=Path(__file__).resolve().parent
def text(name):return (p/name).read_text(encoding='utf-8-sig')
regions=json.loads(text('beijing.geojson'))['features'];points=json.loads(text('points.geojson'))['features'];seen=set();stations=[]
for f in points:
 x,y=f['geometry']['coordinates'][:2];name=f['properties']['name'];xy=(round(float(x),5),round(float(y),5))
 if 115.4<xy[0]<117.55 and 39.45<xy[1]<41.1 and xy not in seen:
  seen.add(xy);stations.append([*xy,name])
print(len(stations),[(min(a),statistics.median(a),max(a)) for a in zip(*[r[:2] for r in stations])],stations[:2]);print([r['geometry']['type'] for r in regions][:5])
geo=json.dumps([regions,stations],ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
layout=text('layout.html').replace('<nav class="nav">','<nav class="nav"><button data-view="mapview">北京地图</button>').replace('<section id="overview"','<section id="overview"').replace('<footer class="foot">',text('map.html')+'<footer class="foot">').replace('<p><b>历史回放','<p><b>北京地图</b>　行政区边界取自阿里云 DataV（110000_full），点位来自高德 Loca 充电站示例，未与订单逐站匹配。模拟压力指数以当日最大小时为 100，叠加固定的站点权重和小时波动；85 以上标红。小车沿示意弧线朝站点移动，无 GPS、实际道路或排队含义。错峰比例仅作情景假设，全天笔数守恒。</p><p><b>历史回放')
app=text('app.js').replace("$('.axis')","$('#overview .axis')").replace('function navigate(v){view=v;',"function navigate(v){stopMap();view=v;").replace("if(v==='overview'){resize();chart();wake()}","if(v==='overview'){resize();chart();wake()}else if(v==='mapview'){syncMap();}").replace("date=$('#date').value;","date=$('#date').value;")
app+='\nconst [regions,pois]='+geo+';\n'+text('map.js')
(p/'index.html').write_text(layout.replace('__CODE__',app).replace('__DATA__',text('daily.json')),encoding='utf-8')
