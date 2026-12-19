from pathlib import Path
import json,csv,base64,statistics
import numpy as np
def fit(X,Y,test):
 norms=np.linalg.norm(X,axis=0)
 if not (norms>0).all():return None
 x=X/norms
 b,_,rank,_=np.linalg.lstsq(x,Y,rcond=1e-10)
 if rank!=len(norms):return None
 return (test/norms)@b
def evaluate(x,y,seeds,h,d):
 out=[]
 for i,seed in enumerate(seeds):
  m=np.arange(len(seeds))!=i
  X=x[m,0];Y=y[m,0]
  preds={'zero':np.zeros_like(y[i])}
  for label,ix in [('energy',[0]),('charge',[1]),('both',[0,1])]:
   preds[label]=fit(X[:,ix],Y,x[i][:,ix])
  den=np.prod(np.linalg.norm(X,axis=0))
  for j,arm in enumerate(['full','perpendicular']):
   r=dict(h=h,dt=d,seed=seed,arm=arm,E=x[i,j,0],Q=x[i,j,1],correlation=X[:,0]@X[:,1]/den if den else None)
   norm=np.linalg.norm(y[i,j])
   for label,v in preds.items():
    err=v[j]-y[i,j] if v is not None and norm>0 else None
    r[label]=np.linalg.norm(err)/norm if err is not None else None
    r[label+'Max']=np.max(abs(err)) if err is not None else None
   r['passed']=all(r[k] is not None for k in preds) and r['both']<min(r['zero'],r['energy'],r['charge'])
   out.append(r)
 return out
def main():
 groups={};rows=[]
 for f in sorted(Path('results').glob('*/*/*.out')):
  _,h,d,_,_,seed=map(float,f.stem.split('_'))
  g=groups.setdefault((h,d),{})
  assert seed not in g and seed in range(3201,3209)
  g[int(seed)]=json.loads(f.read_text())
 print(sum(map(len,groups.values())),'of 24 batches')
 for (h,d),g in groups.items():
  print(h,d,len(g))
  if len(g)!=8:continue
  seeds=sorted(g)
  x=np.array([[g[s]['E'],g[s]['Q']] for s in seeds]).transpose(0,2,1)
  y=np.array([np.frombuffer(base64.b64decode(g[s]['history'],validate=True),dtype='<f8').reshape(30001,2).T for s in seeds])
  assert np.isfinite(x).all() and np.isfinite(y).all()
  res=evaluate(x,y,seeds,h,d)
  rows.extend(res)
  for arm in ('full','perpendicular'):
   a=[r for r in res if r['arm']==arm]
   ok=[r['both'] for r in a if r['both'] is not None]
   print(h,d,arm,len(ok),sum(r['passed'] for r in a),statistics.median(ok) if ok else None)
 if rows:
  with open('summary.csv','w') as f:
   w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
if __name__=='__main__':main()
