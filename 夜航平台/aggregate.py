from pathlib import Path
import zipfile,tempfile,shutil,json,csv,io
import duckdb
here=Path(__file__).resolve().parent
z=zipfile.ZipFile(here.parent/'EV_Beijing_V8.zip'); root='EV8/v5/EV4/beijing/'
def read(f):return csv.DictReader(io.StringIO(z.read(root+f).decode('utf-8-sig')))
ref={r['time'][:13]:int(r['starts']) for r in read('data/beijing_hourly.csv') if r['kept']=='True'}
con=duckdb.connect();con.execute('set threads=4');con.execute("set memory_limit='1GB'")
days={}
with tempfile.TemporaryDirectory() as td:
 path=Path(td);stations=path/'stations.csv';stations.write_bytes(z.read(root+'results/station_panel.csv'))
 con.execute('create table stations as select station_id, floor((try_cast(split_part(geocoding,\'_\',1) as int)-9894)/4)::int x, floor((try_cast(split_part(geocoding,\'_\',2) as int)-4434)/4)::int y from read_csv_auto(?)',[str(stations)])
 for month in ['01','07']:
  p=path/(month+'.parquet')
  with z.open(root+f'source/orders_2025-{month}_public.parquet') as f,p.open('wb') as o:shutil.copyfileobj(f,o)
  con.execute('create or replace temp view orders as select station_id,charge_start_time as t from read_parquet(\''+p.as_posix().replace("'","''")+"') where day(charge_start_time) between 2 and 29")
  totals=con.execute("select strftime(t,'%Y-%m-%d %H'),count(*),count(distinct station_id),count(*) filter(where minute(t)<15),count(*) filter(where minute(t)>=45) from orders group by 1 order by 1").fetchall()
  assert len(totals)==672
  for tm,n,k,a,b in totals:
   assert n==ref[tm],(tm,n,ref[tm]);days.setdefault(tm[:10],[]).append([n,k,a,b,[]])
  rows=con.execute("select strftime(t,'%Y-%m-%d %H'),x,y,count(*) from orders join stations using(station_id) where abs(x)<=11 and abs(y)<=10 group by 1,2,3 order by 1,2,3").fetchall()
  for tm,x,y,n in rows:days[tm[:10]][int(tm[11:])][4].extend([x,-y,n])
  print(month,sum(r[1] for r in totals),len(rows),flush=True)
assert all(len(d)==24 for d in days.values())
(here/'daily.json').write_text(json.dumps(days,separators=(',',':')),encoding='utf-8')
