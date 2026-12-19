from pathlib import Path
import csv
exec(Path('../../round518/breath/fit.py').read_text().split('def compare')[0])
rows=[]
for fam in ('mixed','pure','weak'):
 for h,dt in ((1.5,.05),(1.5,.025),(1.0,.05)):
  try:r,m=[[dict(np.load(f'{fam}_uniform_{mode}_{s}0.005_5200_{h}_{dt}_70.npz')) for s in ('','-')] for mode in ('rest','kick')]
  except FileNotFoundError:continue
  group=[]
  for start in [200,400]:
   t=np.arange(start,5151)
   for x,y,z in [('peak','amp','phase'),('centroid','ac','pc')]:
    slope=lambda a,k:np.array([np.polyfit(t,d[k][t],1)[0] for d in a])
    period=lambda a:fit(t,np.log(a[0][y][t]/a[1][y][t]))[:2]
    p0,q0=period(r);p,q=period(m);w0=slope(r,z);w=slope(m,z)
    pred=np.sqrt(1-slope(m,x)**2)
    group.append(dict(fam=fam,h=h,dt=dt,start=start,track=x,p0=p0,p=p,r20=q0,r2=q,slowCycles=np.ptp(t)/max(p,p0),slowErrPct=100*(p0/p/pred.mean()-1),fastErrPct=100*((w/w0)/pred-1).mean()))
  spread=max(np.ptp(u)/np.mean(u) for u in [[a[k] for a in group] for k in ('p0','p')])
  for a in group:
   a.update(spread=spread,eligible=spread<.03 and min(b['slowCycles'] for b in group)>=2 and min(min(b['r20'],b['r2']) for b in group)>.95)
   print(*a.values())
  rows.extend(group)
if rows:
 with open('extended.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
