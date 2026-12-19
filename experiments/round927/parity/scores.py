import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
import csv
c=.712768189823743
def changes(mask):
 r,code,cut,d,h,dt=mask.stem.split('_')
 local=Path(mask.name.replace(r+'_','mask-10_'))
 base=Path('../../round906/scatter')
 if local.exists():ref=local
 elif code=='0':ref=base/f'forecast_{d}_{h}_{dt}.npz'
 elif cut=='0':ref=base/f'charged{code}_{d}_{h}_{dt}.npz'
 else:ref=base/f'local{code}r{cut}b0_{d}_{h}_{dt}.npz'
 if not ref.exists():return
 d=int(d);u=np.arange(1081)
 x=np.load(mask)['x'];a=np.load(ref)['x'];z=x-a
 b=np.array([a[1,0]-a[0,0],x[1,0]-x[0,0],z[1,0]-z[0,0],z[1,1]-z[0,1],z[0,0],z[1,0]])*1e6
 g=CubicSpline(u,b.T)
 for label,t in ([('480',np.arange(480,721)),('600',np.arange(600,721))] if d==200 else [])+[('pre',np.arange(-160,-39)+2*d/c),('post',np.arange(40,161)+2*d/c)]:
  m=np.polyfit(t,g(t),1)[0]
  yield dict(mask=int(r[4:]),code=code,cut=int(cut),D=d,h=float(h),dt=float(dt),window=label,unmasked=m[0],masked=m[1],change=m[2],point=m[3],W=m[4],M=m[5],max_delta=max(abs(g(t)[:,2])))
if __name__=='__main__':
 rows=[]
 for file in sorted(Path('.').glob('mask*.npz')):
  if 'mask-10_' not in file.name:rows.extend(changes(file))
 rows.sort(key=lambda x:(x['h'],x['dt'],x['D'],x['mask'],x['window'],x['code'],-x['cut']))
 print(*rows[0].keys())
 for r in rows:print(*[v if isinstance(v,str) else f'{v:.7g}' for v in r.values()])
 with open('results.csv','w') as out:
  w=csv.DictWriter(out,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
