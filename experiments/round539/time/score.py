from pathlib import Path
import csv
base=Path('../../round518/breath')
exec((base/'fit.py').read_text().split('def compare')[0])
def get(fam,mode,dt,reference):
 folder=base/('r526' if mode=='kick' else 'r518_4') if reference else Path('.')
 suffix='0.05_70.trace' if reference else f'{dt}_70'
 return [dict(np.load(folder/f'{fam}_{mode}_{s}0.005_2100_1.5_{suffix}.npz')) for s in ('','-')]
def measure(data,x,y,z,t):
 v,c=[np.array([np.polyfit(t,d[k][t],1)[0] for d in data]) for k in (x,z)]
 u,w=[np.log(d[y][t]) for d in data]
 return v,c,np.array([fit(t,a)[:2] for a in (u,w,u-w)]).T
rows=[]
for fam in ['mixed','pure']:
 dt=.025 if Path.cwd().name=='time' else .05
 for ref in (True,False):
  try:r,m=[get(fam,k,dt,ref) for k in ('rest','kick')]
  except FileNotFoundError:continue
  for start in [200,400]:
   t=np.arange(start,2051)
   for det in [('peak','amp','phase'),('centroid','ac','pc')]:
    v,c,(p,R)=measure(m,*det,t)
    _,c0,(p0,R0)=measure(r,*det,t)
    pred=np.sqrt(1-v*v)
    rel=100*(p0/p/np.r_[pred,pred.mean()]-1)
    print(fam,ref,start,det[0],'slow err%',np.round(rel,4),'fast ppm',np.round(1e6*(c/c0-pred),3),'splitting % rest,kick',*[round(100*np.ptp(u[:2])/np.mean(u[:2]),4) for u in [p0,p]])
    for i,name in enumerate(['plus','minus','diff']):
     rows.append(dict(fam=fam,ref=ref,start=start,det=det[0],name=name,rest=p0[i],kick=p[i],r2rest=R0[i],r2kick=R[i],cycles=np.ptp(t)/max(p[i],p0[i]),slowErr=rel[i],fastErrPPM=1e6*np.r_[c/c0-pred,(c/c0-pred).mean()][i]))
  for name in ['plus','minus','diff']:
   panel=[a for a in rows if (a['fam'],a['ref'],a['name'])==(fam,ref,name)]
   cycles=min(a['cycles'] for a in panel)
   spread=max(np.ptp(z)/np.mean(z) for z in [[a[m] for a in panel] for m in ['rest','kick']])
   print(fam,ref,name,'cycles,spread,pass',cycles,spread,cycles>=2 and spread<.03)
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
