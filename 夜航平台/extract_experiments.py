from pathlib import Path
import pandas as pd,zipfile,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
p=Path(__file__).resolve().parent
files=['v6/launch/pred.csv','v6/launch/pred_state.csv','v5/forecast/results/trace.csv.gz','v8/welfare/account.csv','v8/contract/results/matched_transfers.csv','v8/contract/results/leave_one_out.csv']
def load(n):
 with zipfile.ZipFile(p.parent/'EV_Beijing_V8.zip') as z:return pd.read_csv(z.open('EV8/'+n),compression='gzip' if n.endswith('gz') else None)
with ThreadPoolExecutor(4) as pool:pred,state,trace,wel,contracts,leave=pool.map(load,files)
keys=['tag','window','t','h'];x=pred.merge(state,on=keys,validate='1:1').merge(trace,on=keys,validate='1:1');assert len(x)==4632
print('welfare',wel[wel.method.isin(['integer','fluid7_int'])].groupby(['month','case']).size(),flush=True)
for n in ['v8/welfare/README.md','v6/launch/README.md']:
 with zipfile.ZipFile(p.parent/'EV_Beijing_V8.zip') as z:
  t=z.read('EV8/'+n).decode('utf-8-sig');print(t[330:720],t[1170:1430] if 'welfare' in n else t[2290:2940])
mods=['Launch','FlatCalendar','NoTiming','NoEventInputs','NoRecentLearner','FixedShape','FlagAlert','PureTime']
windows=[];scores=[]
for (tag,window,h),g in x.groupby(['tag','window','h'],sort=False):
 g=g.sort_values('origin');times=pd.to_datetime(g.origin)+pd.Timedelta(hours=1);assert (pd.to_datetime(g.target)==times+pd.Timedelta(hours=h-1)).all();assert not g.duplicated('t').any()
 metrics=[100*(g[m]-g.truth).abs().sum()/g.truth.sum() for m in mods];scores.append(metrics[0]);cols=['truth',*mods,'confidence','local','gate','factor','intra','flow_ratio','alert','obs_wet','storm','rain_center','f_precipitation','Alert'];rows=json.loads(g[cols].round(5).to_json(orient='values'));windows.append(dict(tag=tag,window=window,h=int(h),scores=np.round(metrics,4).tolist(),times=times.dt.strftime('%Y-%m-%d %H:%M').tolist(),rows=rows))
assert len(windows)==36 and abs(np.mean(scores)-11.074)<.002;print('WAPE',np.mean(scores))
w=wel[wel.method.isin(['integer','fluid7_int','integer21','none','static_int'])];w=w[['method','case','month','moved','applicants','rejected','freed','rebound','relief','electric_yuan','service_yuan','delay_yuan','grid_yuan','station_yuan','driver_yuan','surplus_yuan','slots']];assert np.allclose(w.grid_yuan+w.station_yuan+w.driver_yuan,w.surplus_yuan,atol=.00001)
c=contracts.merge(leave.rename(columns={'excluded':'station_id'})[['policy','station_id','gain_upper_yuan','coalition_yuan','blocks_equal_split']],on=['policy','station_id'],validate='1:1');assert len(c)==32
for _,d in c.groupby('policy'):
 for col in ['transfer_yuan','equal_transfer_yuan','minflow_transfer_yuan']:assert abs(d[col].sum())<1e-5
print(c.groupby('policy').blocks_equal_split.sum());print('trace columns',cols);print('sample',windows[-4]['rows'][0]);print(w[(w['case']=='base')&(w.month==0)].round(2).to_string(index=False))
def records(d):return json.loads(d.round(7).to_json(orient='records'))
(p/'experiment.json').write_text(json.dumps(dict(windows=windows,models=mods,accounts=records(w),contracts=records(c)),ensure_ascii=False,separators=(',',':'),allow_nan=False),encoding='utf8')
