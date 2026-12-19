import csv,statistics,numpy as np
from pathlib import Path
def key(r):return int(r['run']),float(r['h']),float(r['dt']),int(r['seed'])
refs={key(r):r for r in csv.DictReader(open('../../round1523/trends/summary.csv'))}
signals={};rows=[];checks=[]
for f in sorted(Path('results').glob('*/*/*.out')):
 _,h,d,_,_,s=map(float,f.stem.split('_'))
 k=int(f.parts[1]),h,d,int(s)
 if k not in refs:continue
 a=np.fromfile(f,dtype='<f8')
 assert len(a)==30001 and k not in signals
 checks.append(abs(abs(a).max()-float(refs[k]['peak'])))
 signals[k]=a
n=15001
t=(np.arange(30001)-7500)/7500
A=np.column_stack([np.ones(len(t)),t])
def detrend(y):return y-A@np.linalg.lstsq(A[:n],y[:n],rcond=None)[0]
def rms(y):return float(np.sqrt(np.mean(y*y)))
for k,y in signals.items():
 run,h,d,s=k
 ids=[(1466,h,d,j) for j in range(3201,3209)]
 if not all(j in signals for j in ids):continue
 train=[j for j in ids if j[-1]!=s]
 assert len(train)==7 and k not in train
 B=detrend(np.column_stack([signals[j] for j in train]))
 z=detrend(y)
 _,sv,V=np.linalg.svd(B[:n],full_matrices=False)
 count=min(3,int(np.sum(sv>1e-10*sv[0])))
 P=(B@V[:count].T)/sv[:count]
 assert np.max(abs(P[:n].T@P[:n]-np.eye(count)))<1e-8
 assert np.max(abs(A[:n].T@P[:n]),initial=0)<1e-7
 err=rms(z[n:])
 checks.append(abs(err-float(refs[k]['linear'])))
 row=dict(run=run,h=h,dt=d,seed=s,line=err,power=sum(sv[:2]**2)/sum(sv**2),rank=count)
 for j in (1,2,3):
  out=None
  if j<=count:
   Q=P[:,:j]
   out=rms(z[n:]-Q[n:]@(Q[:n].T@z[:n]))
  row['err'+str(j)]=out
  row['ratio'+str(j)]=out/err if out is not None and err else None
 rows.append(row)
assert max(checks,default=0)<1e-9
print(len(rows),'of 48 batches',len(signals),'signals',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted(set(key(r)[:3] for r in rows)):
  g=[r for r in rows if key(r)[:3]==k]
  print(*k,len(g),min(r['power'] for r in g))
  for j in (1,2,3):
   vals=[r['ratio'+str(j)] for r in g if r['ratio'+str(j)]!=None]
   print(j,len(vals),sum(v<1 for v in vals),statistics.median(vals) if vals else None,max(vals,default=None))
