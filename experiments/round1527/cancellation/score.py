from pathlib import Path
import numpy as np,json,csv,statistics
root=Path('../../round1524/shared')
parent=Path('../../round1525/launch')
refs={(float(r['h']),float(r['dt']),int(r['seed'])):r for r in csv.DictReader(open(parent/'summary.csv'))}
signals={}
for f in (parent/'results/1466').glob('*/*.out'):
 _,h,d,_,_,s=map(float,f.stem.split('_'))
 k=h,d,int(s)
 if k not in refs:continue
 assert k not in signals
 signals[k]=json.loads(f.read_text()),np.fromfile(root/f.relative_to(parent),dtype='<f8')
def rms(v):return float(np.sqrt(v@v/len(v)))
rows=[];checks=[]
for h,d in sorted({k[:2] for k in signals}):
 keys=[(h,d,s) for s in range(3201,3209)]
 if not all(k in signals for k in keys):continue
 X,Y=map(np.array,zip(*(signals[k] for k in keys)))
 for j,k in enumerate(keys):
  def fit(exclude):
   mask=[i for i in range(8) if i not in exclude]
   B,_,rank,_=np.linalg.lstsq(X[mask],Y[mask],rcond=None)
   assert rank==2
   return X[j,:,None]*B
  a,b=fit([j]);p=a+b;v=Y[j];e=p-v
  scale=rms(a)+rms(b)
  Q,R=np.linalg.qr(np.column_stack((p,a)),mode='reduced')
  assert np.linalg.matrix_rank(R)==2
  weights=Q.T@e
  parts=weights**2/(e@e)
  outside=rms(e-Q@weights)
  checks.extend([abs(float(parts.sum())+(outside/rms(e))**2-1),abs(rms(e)/rms(v)-float(refs[k]['both'])),abs(abs(e).max()-float(refs[k]['maximum']))])
  other=[rms(fit([j,i]).sum(0)-v)/rms(v) for i in range(8) if i!=j]
  rows.append(dict(h=h,dt=d,seed=k[-1],cancel=1-rms(p)/scale,ordinary=rms(a),central=rms(b),prediction=rms(p),target=rms(v),absolute=rms(e),scaled=rms(e)/scale,parallel=parts[0],other=parts[1],outside=(outside/rms(e))**2,floor=outside/rms(v),gain=float(p@v/(p@p)),best=min(other),worst=max(other)))
assert max(checks,default=0)<1e-9
print(len(rows),'of 24 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:
  print(*[round(r[k],6) for k in ('h','dt','seed','cancel','absolute','scaled','parallel','outside','floor','gain','best','worst')])
