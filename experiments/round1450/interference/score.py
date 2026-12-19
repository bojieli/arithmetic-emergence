from pathlib import Path
import numpy as np,base64,json,csv,hashlib
def peak(x):return float(np.max(abs(x)))
def save(name,rows):
 if rows:
  with open(name,'w') as f:
   w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
groups={};errors=[]
files=sorted(Path('results').glob('*/*/*.out'))
for f in files:
 run=f.parts[-3]
 folder={'1369':'seeded','1451':'diagonal'}[run]
 ref=Path('../../round'+run)/folder/'results'/f.parent.name/f.name
 rows=json.loads(ref.read_text())['rows']
 _,h,d,angle,_,_=map(float,f.stem.split('_'))
 q=np.frombuffer(base64.b64decode(json.loads(f.read_text()),validate=True),dtype='<f8').reshape(30001,2)
 for i,e in enumerate((0,.006)):
  y=q[:,i]/q[0,i]-1
  for t in (4800,7500,15000):
   r,=[r for r in rows if r['stop']==t and r['eps']==e and r['noise']==1e-6]
   errors.append(abs(peak(y[:2*t+1])-r['drift']))
  group=groups.setdefault((h,d,int(angle)//4,e),{})
  key=run,int(angle)%4
  assert key not in group
  group[key]=y
assert max(errors,default=0)<1e-10
print(len(files),'of 48 batches',len(errors),'checks',max(errors,default=0))
out=[];train=[]
folder=Path('forecasts');folder.mkdir(exist_ok=True)
for key,g in sorted(groups.items()):
 if any(('1369',j) not in g for j in range(4)):continue
 a,b,c,d=(g['1369',j] for j in range(4))
 C=(a+b+c+d)/4;X=(a-b)/2;Y=(c-d)/2;D=(a+b-c-d)/4
 P=np.array([X+Y,-X-Y,Y-X,X-Y])/np.sqrt(2)
 pred=C+P
 path=folder/('_'.join(map(str,key))+'.bin')
 blob=pred.astype('<f8').tobytes()
 if not path.exists():path.write_bytes(blob)
 assert path.read_bytes()==blob
 sha=hashlib.sha256(blob).hexdigest()
 for t in (4800,7500,15000):
  s=slice(0,2*t+1)
  base=dict(zip(['h','dt','direction','eps'],key),stop=t)
  train.append(dict(**base,cos2=peak(D[s])/peak(np.hypot(X[s],Y[s])),sha=sha,**{'peak'+str(j):peak(v[s]) for j,v in enumerate(pred)}))
  if any(('1451',j) not in g for j in range(4)):continue
  actual=np.array([g['1451',j][s] for j in range(4)])
  odd=(actual[::2]-actual[1::2])/2
  match=(np.max(abs(pred[:,s]),axis=1)<.001)==(np.max(abs(actual),axis=1)<.001)
  out.append(dict(**base,relative=peak(actual-pred[:,s])/peak(actual),odd=peak(odd-P[::2,s])/peak(odd),correct=int(match.sum()),sin2=peak((actual[0]+actual[1]-actual[2]-actual[3])/4),**{'actual'+str(j):peak(v) for j,v in enumerate(actual)}))
save('training.csv',train);save('summary.csv',out)
print(len(train),'training rows',len(out),'tests')
for r in out:print(*r.values())
if len(files)==48:assert len(train)==len(out)==36
