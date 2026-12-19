from pathlib import Path
import sys,json,hashlib,base64,csv
import numpy as np
root=Path('../../round1570/flux')
sys.path.insert(0,str(root))
from evaluate import gains,mapping,estimate
dest=Path('forecasts');dest.mkdir(exist_ok=True)
target=Path('../../round1614/cancel/results')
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

 return np.stack([x,y]),d['control'],w
def digest(v):return hashlib.sha256(np.ascontiguousarray(v,dtype='<f8').tobytes()).hexdigest()
def process(f):
 h=float(f.stem.split('_')[1]);seed=int(f.stem.split('_')[-1])
 item=compute(f)
 if item is None:return
 (x,y),control,w=item
 p=np.stack([x+y/3.6,x-y/3.6])
 name=dest/(f.stem+'.json')
 g=target/f.parent.name/f.name
 record=dict(h=h,seed=seed,tuning=seed in (4001,4007),control=control,weight=w,sha256=digest(p),same=rms(p[0]),opposite=rms(p[1]),ratio=norm(p[0],p[1]))
 if not name.exists():
  with name.open('x') as out:json.dump(dict(record,prior=g.exists()),out)
 saved=json.loads(name.read_text());prior=saved.pop('prior')
 assert record==saved
 if not g.exists():return
 actual=compute(g)
 if actual is None:return
 z,ref,w2=actual
 assert control==ref and w==w2
 for i,label in enumerate(['same','opposite']):
  err=p[i]-z[i]
  rows.append(dict(h=h,seed=seed,tuning=record['tuning'],prior=prior,label=label,actual=rms(z[i]),predicted=rms(p[i]),relative=norm(err,z[i]),scaled=norm(err,p[1]),common=norm(err.mean(1),p[1]),difference=norm(np.diff(err,axis=1),p[1]),peak=float(abs(err).max())))
for f in sorted(root.glob('results/*/*.out')):process(f)
print(len(list(dest.glob('*.json'))),'sealed forecasts',len(rows)//2,'compared')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*r.values())
