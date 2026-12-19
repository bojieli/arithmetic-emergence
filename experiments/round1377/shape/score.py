from pathlib import Path
import csv,numpy as np,json,hashlib
from jobs import schedule
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
mass=np.array([.4156269377774534,.3594356706798569])
records={};checks=[];hashes=[]
for f in sorted(Path('results').glob('*/*.out')):
 L,h,dt,e,mode,seed,pct=expected[f.name]
 key=(pct,e,mode,L,h)
 assert key not in records
 a=np.fromfile(f,dtype='<f8').reshape(9601,29)
 assert np.isfinite(a).all()
 hashes.append(hashlib.sha256(a).hexdigest()+'  '+str(f))
 b=a[:,5:].reshape(-1,3,8)
 z=b[:,:,0:4:2]+1j*b[:,:,1:4:2]-1j*(b[:,:,4:8:2]+1j*b[:,:,5:8:2])/mass
 step=np.angle(z[1:]*z[:-1].conj())
 readable=step.min()>0 and step.max()<np.pi and (abs(z)/abs(z[:1])).min()>.05
 p=np.unwrap(np.angle(z),axis=0);p-=p[:1].copy()
 age=1200*p[2400:]/p[2400]
 rates=(age[2400:]-age[:-2400])/1200-1
 peak=lambda x:float(abs(x).max())
 x=dict(beta=pct/100,e=e,mode=mode,L=L,h=h,dt=dt,readable=bool(readable),energy=peak(a[::24,0]/a[0,0]-1),retention=float(a[:,2].min()/a[0,1]),charge=peak(a[:,4]/a[0,4]-1))
 for j,k in enumerate(['mean','pole','equator']):
  x[k+'Individual']=peak(rates[:,j])
  x[k+'Pair']=peak(rates[:,j,0]-rates[:,j,1])
  x[k]=max(x[k+'Individual'],x[k+'Pair'])
 x['spatial']=peak(rates[:,1]-rates[:,2])
 x['agegap']=peak(age[:,1]-age[:,2]-(age[0,1]-age[0,2]))
 x['worst']=max(x[k] for k in ['mean','pole','equator','spatial'])
 x['pass']=bool(readable and x['worst']<=.0005 and x['charge']<.001 and x['energy']<=1e-5 and x['retention']>=.5)
 if e==0:
  assert x['spatial']<1e-8
  if h==1:
   for ref in Path('../../round1364/partition/results').glob(f'*/1.25_1_0.0625_3_{pct}_158.out'):
    y,=[r for r in json.loads(ref.read_text())['rows'] if r['eps']==.006 and r['stop']==4800 and r['noise']==1e-6]
    checks.extend(abs(x[k]-y[v]) for k,v in [('mean','selfpeak'),('charge','drift'),('retention','retention')])
 records[key]=x
print(len(records),'of 24 batches, spherical checks',len(checks),max(checks,default=None))
assert max(checks,default=0)<1e-7
if records:
 Path('raw.sha256').write_text('\n'.join(hashes)+'\n')
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,next(iter(records.values())));w.writeheader();w.writerows(records.values())
 for key,x in sorted(records.items()):
  print(key,*[x[k] for k in ['retention','charge','mean','pole','equator','spatial','pass']])
  if key[-2:]==(8,1):
   for grid in [(4,1),(8,.5)]:
    y=records.get(key[:3]+grid)
    if y:
     delta=[abs(x[k]-y[k]) for k in ['worst','retention','charge']]
     print(grid,delta,'flag',any(a>b for a,b in zip(delta,[.00005,.005,.0001])))
