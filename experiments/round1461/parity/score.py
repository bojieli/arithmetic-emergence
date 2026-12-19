import base64,csv,json,sys
from pathlib import Path
import numpy as np
root=Path('../../round1458/transfer')
sys.path.insert(0,str(root))
from transfer_model import predict,peak
def read():
 for p in (root/'results').glob('*/*/*.out'):
  r=json.loads(p.read_text())
  yield (r['h'],r['d'],r['s']),np.frombuffer(base64.b64decode(r['data'],validate=True),dtype='<f8').reshape(60001,4,2)
def rms(x):return np.mean(x*x)**.5
def split(x):return (x[:,0]-x[:,1])/2,x.mean(axis=1)
def share(x):
 o,e=split(x)
 assert abs(rms(x)**2-rms(o)**2-rms(e)**2)<1e-13
 return (rms(e)/rms(x))**2
env={(float(r['h']),float(r['dt']),float(r['s'])):r for r in csv.DictReader(open('../../round1460/envelope/summary.csv'))}
rows=[]
t=np.arange(60001)*.5
u=t[:9601]
for k,a in sorted(read(),key=lambda x:x[0]):
 if k not in env:continue
 pred=predict(a)
 fit=np.outer(t,(u@pred[:9601].mean(axis=2))/(u@u))
 err=a[:,2:]-fit[:,:,None]
 gap=a[:,2:,0]-a[:,2:,1]
 hit=np.flatnonzero((abs(gap)>.05).any(axis=1))
 for name,i in [('early',37201),('late',48601)]:
  w=slice(i,i+11400)
  o,e=split(gap[w])
  p,q=split(pred[w,:,0]-pred[w,:,1])
  assert abs(rms(o)-float(env[k][name+'gap']))<1e-10
  r=dict(h=k[0],dt=k[1],s=k[2],window=name,ordinary=share(err[w,:,0]),central=share(err[w,:,1]),gap=share(gap[w]),oddError=rms(p-o)/rms(o),evenError=rms(q-e)/rms(e),oddPeak=peak(o),evenPeak=peak(e),first=t[hit[0]] if len(hit) else None)
  rows.append(r)
  if k[2] in (1.125,1.375,1.5):print(*k,name,*[round(v,5) if v is not None else '-' for v in list(r.values())[4:]])
print(len(rows)//2,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
