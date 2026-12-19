from pathlib import Path
import numpy as np,csv,json
refs={(float(r['h']),float(r['dt']),int(r['seed'])):r for r in csv.DictReader(open('../../round1525/launch/summary.csv'))}
data={};checks=[];rows=[];summary=[]
def rms(y):return float(np.sqrt(np.mean(y**2)))
for f in sorted(Path('results/1466').glob('*/*.out')):
 _,h,d,_,_,s=map(float,f.stem.split('_'))
 k=h,d,int(s)
 if k not in refs:continue
 assert k not in data
 a=np.fromfile(f,dtype='<f8').reshape(60001,2)
 b=np.fromfile(Path('../../round1524/shared')/f,dtype='<f8')
 checks.append(abs((a[30000:,0]-a[30000:,1])-b).max())
 data[k]=a
for h,d in sorted({k[:2] for k in data}):
 keys=[(h,d,j) for j in range(3201,3209)]
 if not all(k in data for k in keys):continue
 X=np.array([[float(refs[k][c]) for c in ('x0','x1')] for k in keys])
 Y=np.stack([data[k] for k in keys])
 for j,k in enumerate(keys):
  ix=np.arange(8)!=j
  coef=np.linalg.lstsq(X[ix],Y[ix].reshape(7,-1),rcond=None)[0].reshape(2,60001,2)
  terms=X[j,:,None,None]*coef
  err=terms.sum(0)-Y[j]
  def measure(start,stop):
   a,b=err[start:stop].T
   u,v=Y[j,start:stop].T
   p,q=(terms[:,start:stop,0]-terms[:,start:stop,1])
   return dict(h=h,dt=d,seed=k[2],start=start/2,ordinary=rms(a),central=rms(b),common=rms((a+b)/2),absolute=rms(a-b),relative=rms(a-b)/rms(u-v),scaled=rms(a-b)/(rms(p)+rms(q)),corr=float(np.corrcoef(a,b)[0,1]))
  late=measure(30000,None)
  checks.append(abs(late['relative']-float(refs[k]['both'])))
  blocks=[measure(i,min(i+5000,60001) if i<55000 else None) for i in range(0,60000,5000)]
  rows.extend(blocks)
  summary.append(dict(**late,initial=blocks[0]['relative'],growth=blocks[-1]['absolute']/blocks[0]['absolute'],firstRelative=next((b['start'] for b in blocks if b['relative']>.25),None),firstAbsolute=next((b['start'] for b in blocks if b['absolute']>.0001),None)))
assert max(checks,default=0)<1e-8
print(len(summary),'of 24 batches',len(checks),'checks',max(checks,default=0))
for name,table in [('summary',summary),('blocks',rows)]:
 if table:
  with open(name+'.csv','w') as f:
   w=csv.DictWriter(f,table[0]);w.writeheader();w.writerows(table)
for r in summary:print(*[round(v,7) if v!=None else None for v in r.values()])
