from pathlib import Path
import csv
exec(Path('../../round518/breath/fit.py').read_text().split('def compare')[0])
def read(folder,fam,mode):
 return [dict(np.load(folder/f'{fam}_{mode}_{s}0.005_2100_1.5_0.05_70.npz')) for s in ('','-')]
rows=[]
for fam in ['mixed','pure']:
 ref={}
 for folder in [Path('../../round536/size'),Path('.')]:
  try:r,m=[read(folder,fam,mode) for mode in ('rest','kick')]
  except FileNotFoundError:continue
  group=[]
  for start in [200,400]:
   t=np.arange(start,2051)
   for x,y,z in [('peak','amp','phase'),('centroid','ac','pc')]:
    slope=lambda a,k:np.array([np.polyfit(t,d[k][t],1)[0] for d in a])
    period=lambda a:fit(t,np.log(a[0][y][t]/a[1][y][t]))[:2]
    p0,q0=period(r);p,q=period(m);w0=slope(r,z);w=slope(m,z)
    v=slope(m,x);pred=np.sqrt(1-v*v)
    cycles=p0*abs(w0.mean())/(2*np.pi)
    base=ref.setdefault((start,x),cycles)
    group.append(dict(fam=fam,folder=str(folder),start=start,track=x,carrierCycles=cycles,shiftPct=100*(cycles/base-1),p0=p0,p=p,r20=q0,r2=q,slowCycles=np.ptp(t)/max(p,p0),slowErrPct=100*(p0/p/pred.mean()-1),fastErrPct=100*((w/w0)/pred-1).mean()))
  spread=max(np.ptp(u)/np.mean(u) for u in [[a[k] for a in group] for k in ('p0','p')])
  for a in group:
   a.update(spread=spread,eligible=spread<.03 and min(b['slowCycles'] for b in group)>=2)
   print(*a.values())
  rows.extend(group)
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
