from pathlib import Path
from collections import defaultdict,Counter
import json,math,zipfile,csv,io
from shapely.geometry import shape,Point,box
from shapely.affinity import scale
from shapely.prepared import prep
P=Path(__file__).resolve().parent

def station_catalog(regions):
    sx=111*math.cos(math.radians(40))
    polys=[prep(scale(shape(f['geometry']).buffer(0),xfact=sx,yfact=111,origin=(0,0))) for f in regions]
    with zipfile.ZipFile(P.parent/'EV_Beijing_V8.zip') as z:
        rows=list(csv.DictReader(io.StringIO(z.read('EV8/v5/EV4/beijing/results/station_panel.csv').decode('utf-8-sig'))))
    assert len(rows)==len({r['station_id'] for r in rows})==8553
    groups=defaultdict(list)
    for r in rows:
        groups[r['geocoding']].append([r['station_id'],r['construction_site'],r['charging_gun_num'],r['station_total_power_kw'],int(r['orders_1']),int(r['orders_7'])])
    grids=[]
    totals=[[[0]*17 for _ in range(2)] for _ in range(2)]
    for code,items in sorted(groups.items()):
        x,y=map(int,code.split('_'));c=Point(x+.5,y+.5)
        d=next((j for j,g in enumerate(polys) if g.contains(c)),16)
        robust=d<16 and polys[d].contains(box(x-.75,y-.75,x+1.75,y+1.75))
        for mode,k in enumerate([d if robust else 16,d]):
            for m in range(2):totals[mode][m][k]+=sum(a[4+m]>0 for a in items)
        grids.append([code,d,robust,items])
    assert totals==json.loads((P/'district.json').read_text(encoding='utf-8-sig'))['counts']
    stats={'all':len(rows),'cells':len(grids),'multi_cells':sum(len(g[3])>1 for g in grids),'shared':sum(len(g[3]) for g in grids if len(g[3])>1),'max':max(len(g[3]) for g in grids),'inner':sum(len(g[3]) for g in grids if g[2]),'outside':sum(len(g[3]) for g in grids if g[1]==16)}
    print(stats,flush=True)
    return json.dumps(grids,separators=(',',':'),ensure_ascii=False).replace('<','\\u003c')

def add_catalog(layout,app,regions):
    view=(P/'stations.html').read_text(encoding='utf-8-sig')
    layout=layout.replace('<button data-view="overview"','<button data-view="stationAtlas">充电站分布</button><button data-view="overview"',1).replace('<footer class="foot">',view+'<footer class="foot">',1).replace('<button id="gridMode"','<button id="openAllStations">充电站分布 ↗</button><button id="gridMode"',1)
    assert 'id="atlasCanvas"' in layout and 'data-view="stationAtlas"' in layout
    return layout,app+'\n;(()=>{const source='+station_catalog(regions)+';\n'+(P/'stations.js').read_text(encoding='utf-8-sig')+'\n})();'
