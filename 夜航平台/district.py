from pathlib import Path
import json,zipfile,hashlib,math,io,csv,collections,tempfile,shutil,duckdb,requests,concurrent.futures
from shapely.geometry import shape,Point,box
from shapely.prepared import prep
from shapely.affinity import scale
P=Path(__file__).resolve().parent
Z=zipfile.ZipFile(P.parent/'EV_Beijing_V8.zip');R='EV8/v5/EV4/beijing/'
def text(n):return (P/n).read_text(encoding='utf-8-sig')
def csvrows(f):return list(csv.DictReader(io.StringIO(Z.read(R+f).decode('utf-8-sig'))))
def catalog():
 try:
  from bs4 import BeautifulSoup
  url='https://data.beijing.gov.cn/zyml/ajg/sszsrw/1eea92b4db7a4c9f96a451ab538287de.htm';r=requests.get(url,timeout=15);r.encoding='utf-8';soup=BeautifulSoup(r.text,'html.parser');print('catalog',r.status_code,soup.get_text(' ',strip=True)[:450],[(a.get_text(strip=True)[:25],a.get('href','')[:120]) for a in soup.find_all('a') if '下载' in a.get_text()][:4]);(P/'catalog-source.txt').write_text(soup.get_text(' ',strip=True)[:4500],encoding='utf8')
 except Exception as e:print('catalog unavailable',str(e)[:130])
if __name__=='__main__':
 pool=concurrent.futures.ThreadPoolExecutor(1);task=pool.submit(catalog)
 regs=json.loads(text('beijing.geojson'))['features'];names=[f['properties']['name'] for f in regs]+['未归区'];assert len(regs)==16
 sx=111*math.cos(math.radians(40));sy=111
 shapes=[scale(shape(r['geometry']).buffer(0),xfact=sx,yfact=sy,origin=(0,0)) for r in regs];polys=[prep(g) for g in shapes];centers=[[g.representative_point().x/sx,g.representative_point().y/sy] for g in shapes];neighbors=[[j for j,h in enumerate(shapes) if i!=j and g.boundary.intersection(h.boundary).length>.3] for i,g in enumerate(shapes)]
 rows=csvrows('results/station_panel.csv');ref={r['time'][:13]:int(r['starts']) for r in csvrows('data/beijing_hourly.csv') if r['kept']=='True'};days=sorted({t[:10] for t in ref});dim={};grid={};ages=[1,7];records=[]
 for row in rows:
  code=row['geocoding'];x,y=map(int,code.split('_'))
  if code not in grid:
   point=Point(x+.5,y+.5);d=next((i for i,g in enumerate(polys) if g.contains(point)),16);safe=d!=16 and polys[d].contains(box(x-.75,y-.75,x+1.75,y+1.75));grid[code]=[d if safe else 16,d,x,y,0,0]
  entry=grid[code];m=[int(row['orders_'+str(i)])>0 for i in ages];entry[4]+=m[0];entry[5]+=m[1];records.append([row['station_id'],*entry[:2]])
 counts=[[[0]*17 for m in ages] for q in range(2)];binned=collections.defaultdict(lambda:[0,0]);
 for strict,loose,x,y,a,b in grid.values():
  for k,d in enumerate([strict,loose]):
   counts[k][0][d]+=a;counts[k][1][d]+=b
   if d!=16:
    dest=binned[(k,d,x//4,y//4)];dest[0]+=a;dest[1]+=b
 bins=[[] for _ in range(2)]
 for (k,d,x,y),v in binned.items():bins[k].append([d,round((x*4+2)/sx,5),round((y*4+2)/sy,5),*v])
 data={d:[[[0]*17 for h in range(24)] for _ in range(2)] for d in days};db=duckdb.connect();db.execute('set threads=4');db.execute("set memory_limit='1GB'")
 meta=json.loads(text('figshare_meta.json'));checks={}
 with tempfile.TemporaryDirectory() as td:
  tmp=Path(td)
  with (tmp/'join.csv').open('w',newline='') as out:
   w=csv.writer(out);w.writerow(['station_id','certain','candidate']);w.writerows(records)
  db.execute('create table map as select * from read_csv_auto(?)',[str(tmp/'join.csv')]);assert db.execute('select count(distinct station_id) from map').fetchone()[0]==len(rows)
  for f in meta['files']:
   if not f['name'].endswith('.parquet'):continue
   p=tmp/f['name'];md=hashlib.md5()
   with Z.open(R+'source/'+f['name']) as src,p.open('wb') as out:
    while block:=src.read(1048576):md.update(block);out.write(block)
   assert md.hexdigest()==f['computed_md5'];checks[f['name']]=md.hexdigest()
   if p.name.startswith('stations'):
    assert db.execute('select count(*) from read_parquet(?) join map using(station_id)',[str(p)]).fetchone()[0]==len(rows);continue
   result=db.execute("select strftime(charge_start_time,'%Y-%m-%d'),hour(charge_start_time),certain,candidate,count(*) from read_parquet(?) join map using(station_id) where day(charge_start_time) between 2 and 29 group by 1,2,3,4",[str(p)]).fetchall()
   for day,h,a,b,n in result:data[day][0][h][a]+=n;data[day][1][h][b]+=n
 assert len(data)==56 and len(ref)==1344
 totals=[]
 with (P/'district-hour.csv').open('w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out);w.writerow(['归区假设','日期','小时',*names,'全样本启动笔数'])
  for k in range(2):
   sums=[0]*17
   for d in days:
    for h,a in enumerate(data[d][k]):
     assert sum(a)==ref[f'{d} {h:02}'];sums=[x+y for x,y in zip(sums,a)];w.writerow([['保守估算','中心估算'][k],d,h,*a,sum(a)])
   totals.append(sums)
 print('totals',totals,'counts',counts,'neighbors',neighbors,'July 16 23',data['2025-07-16'][0][23]);assert all(min(r[:-1])>0 for r in totals);assert all(neighbors)
 (P/'district.json').write_text(json.dumps(dict(names=names,centers=centers,neighbors=neighbors,counts=counts,bins=bins,data=data),ensure_ascii=False,separators=(',',':')),encoding='utf8')
 with (P/'district-audit.md').open('w',encoding='utf8') as out:
  out.write('''# 北京公共充电 · 空间归区核查\n\n来源：[Figshare v2](https://doi.org/10.6084/m9.figshare.31952289.v2)；[数据论文](https://doi.org/10.1038/s41597-026-07918-5)；[DataV 区界](https://geo.datav.aliyun.com/areas_v3/bound/110000_full.json)。订单按启动时刻取 2025 年 1 月与 7 月各 2–29 日。原始订单不写入前端。\n\n本地 V8 站点面板按匿名站号连接原订单。论文、发布代码与实际编码原点不一致。把编码 x,y 暂视作以零度为原点的整公里索引，按 (x+0.5)/(111 cos40°)、(y+0.5)/111 投影为候选中心。此假设未被发布方确认。坐标基准、底图偏移、网格原点及取整均有不确定性。候选落在北京境内并不证明归区准确。不能用作精确站址、行政统计或政策实施效果。\n\n保守估算：候选 1 km 格每边再外扩 750 m 后仍完整落在一个区，其他归入未归区。750 m 是敏感性假设，不是误差置信区间。中心估算只按候选中心归区。85_111 等界外记录始终保留在未归区。估算站网以 4 km 格汇总月内有启动记录的站号，显示格心，非逐站地址。\n\n策略：转出区 23 时启动量乘用户给定比例、四舍五入成整笔，转往相邻目标区 23 时或本区 22 时，未归区不变。不估计真实选择、容量、距离、碳排或路线，不代表论文七晚结果。区内峰值按该区原始当天最大值衡量。\n\n''');out.write(f'文件 MD5（与发布方一致）：{checks}。56 天共 {sum(totals[0]):,} 笔，两口径的 1,344 个小时均与 V8 beijing_hourly.csv 一致。\n\n');out.write('|地区|1月站号·保守|7月站号·保守|启动量·保守|启动量·中心|\n|---|---:|---:|---:|---:|\n');
  for i,n in enumerate(names):out.write(f'|{n}|{counts[0][0][i]}|{counts[0][1][i]}|{totals[0][i]}|{totals[1][i]}|\n')
 task.result();pool.shutdown()
