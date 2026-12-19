from pathlib import Path
import sys,json,hashlib,base64,csv
import numpy as np
root=Path('../../round1570/flux')
sys.path.insert(0,str(root))
from evaluate import gains,mapping,estimate
prior=set(Path('prior.txt').read_text().splitlines())
rows=[]
def rms(x):return float(np.sqrt(np.mean(x*x)))
def norm(x,y):return rms(x)/rms(y) if rms(y)>1e-14 else None
def compute(f):
 d=json.loads(f.read_text())
 raw=base64.b64decode(d['ages'],validate=True)
 assert hashlib.sha256(raw).hexdigest()==d['check']
 a=np.frombuffer(raw,dtype='<f8').reshape(5,112786,2)
 _,h,_,_,_,seed=f.stem.split('_')
 h=float(h);seed=int(seed)
 row=d['rows'][0]
 _,w=estimate(row['gram'],row['B'],h)
 if w is None:return
 z=[mapping(y[:56401]*gains['site'][:2],'site',h,w,True) for y in a]
 if any(y is None for y in z):return
 x=(z[1]-z[2])[12021:]
 y=(z[3]-z[4])[12021:]
 for name,v in [('inner',x),('outer',y)]:
  if (seed,h,name) not in ref:return
  assert abs(ref[seed,h,name]-rms(v))<1e-10
 n=34211-12021
 for centered in (False,True):
  u=x-x[:n].mean(0) if centered else x
  v=y-y[:n].mean(0) if centered else y
  gain=float(np.sum(u[:n]*v[:n])/np.sum(u[:n]**2))
  r=gain*u-v
  def test(z):return z[n:]
  def common(z):return test(z).mean(1)
  def diff(z):return np.diff(test(z),axis=1)
  rows.append(dict(seed=seed,h=h,prior=str(f) in prior,checked=d['checked'],centered=centered,gain=gain,fit=norm(r[:n],v[:n]),late=norm(test(r),test(v)),common=norm(common(r),common(v)),relative=norm(diff(r),diff(v)),absolute=rms(test(r)),outer=rms(test(v))))
ref={(int(r['seed']),float(r['h']),r['region']):float(r['rms']) for r in csv.DictReader(open(root/'contrasts.csv')) if r['rms']}
files=sorted(root.glob('results/*/*.out'))
for f in files:compute(f)
print(len(files),'of 24 batches, verified pairs',len(rows)//2)
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*r.values())
