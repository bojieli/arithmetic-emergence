from pathlib import Path
import numpy as np,json,base64,hashlib,csv
from model import forecast,metrics,peak
training=Path('../../round1450/interference/results')
groups={};checks=[];rows=[];frozen=[]
folder=Path('forecasts');folder.mkdir(exist_ok=True)
def read(root,run,sub):
 for f in sorted(root.glob('*/*.out')):
  _,h,d,angle,_,_=map(float,f.stem.split('_'))
  ref=Path('../../round'+run)/sub/'results'/f.parent.name/f.name
  a=json.loads(ref.read_text())['rows']
  q=np.frombuffer(base64.b64decode(json.loads(f.read_text()),validate=True),dtype='<f8').reshape(30001,2)
  for i,e in enumerate((0,.006)):
   y=q[:,i]/q[0,i]-1
   for t in [4800,7500,15000]:
    r,=[r for r in a if r['eps']==e and r['noise']==1e-6 and r['stop']==t]
    checks.append(abs(r['drift']-peak(y[:2*t+1])))
   g=groups.setdefault((h,d,int(angle)//4,e),{})
   j=int(angle)%4+{'1369':0,'1451':4,'1494':8}[run]
   assert j not in g
   g[j]=y
for run,sub in [('1369','seeded'),('1451','diagonal')]:read(training/run,run,sub)
assert max(checks,default=0)<1e-10
paths={}
for k,g in sorted(groups.items()):
 if len(g)!=8:continue
 blob=forecast(np.stack([g[j] for j in range(8)])).tobytes()
 path=folder/('_'.join(map(str,k))+'.bin')
 digest=hashlib.sha256(blob).hexdigest()
 seal=path.with_suffix('.sha256')
 line=digest+'  '+str(path)+'\n'
 if not path.exists():
  assert not seal.exists()
  with path.open('xb') as f:f.write(blob)
  with seal.open('x') as f:f.write(line)
 assert path.read_bytes()==blob and seal.read_text()==line
 frozen.append(line);paths[k]=path
Path('predictions.sha256').write_text(''.join(frozen))
read(Path('results'),'1494','midpoints')
for key,g in sorted(groups.items()):
 if len(g)<12:continue
 pred=np.fromfile(paths[key],dtype='<f8').reshape(3,4,30001)
 y=np.stack([g[j] for j in range(8,12)])
 for t in [4800,7500,15000]:
  n=2*t+1
  for j in range(3):
   rows.append(dict(zip(['h','dt','direction','eps'],key),stop=t,order=j+1,**metrics(pred[j,:,:n],y[:,:n])))
assert max(checks,default=0)<1e-10
print(len(frozen),'of 12 forecasts',len(rows),'of 108 tests',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:
  if r['stop']==15000:print(*r.values())
