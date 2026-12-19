from jobs import schedule
import sys
from pathlib import Path
import csv,json,numpy as np
x=np.array([0.,.2,-.2,.5,-.5,1.,-1.])
weights={}
for k,p in [('pooled2',2),('pooled3',3),('separate3',3)]:
 X=np.column_stack(([x>0,x<0] if k=='separate3' else [np.ones_like(x)])+[x**j for j in range(1,p+1)])
 for s in [1,-1]:
  t=np.array([0]*(X.shape[1]-p)+[(s*2)**j for j in range(1,p+1)])
  w=t@np.linalg.pinv(X)
  assert max(abs(w@X-t))<1e-11
  weights[k,s]=w
 print(k,np.linalg.norm(w))

test='--replay' in sys.argv
checks=[];rows=[];pairs={};digests=set()
if test:
 ref={(float(r['h']),float(r['dt']),float(r['beta']),int(r['sign']),float(r['noise']),r['method']):r for r in csv.DictReader(open('../../round1482/independent/summary.csv'))}
 for f in Path('../../round1482/independent/results/1376').glob('*/*.out'):
  _,h,d,_,b,seed=map(float,f.stem.split('_'))
  a=json.loads((Path('../../round1375/regression/results/1373')/f.parent.name/f.name).read_text())
  pairs[h,d,b,seed]={0:json.loads(f.read_text()),1:a}
else:
 expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
 assert len(expected)==48
 for f in Path('results').glob('*/*.out'):
  _,h,d,_,b,seed,arm=expected[f.name]
  data=json.loads(f.read_text())
  assert data['sha256'] not in digests and len(data['sha256'])==64
  digests.add(data['sha256'])
  batch=pairs.setdefault((h,d,b,seed),{})
  assert arm not in batch
  batch[arm]=data['rows']
  assert len(batch[arm])==10
  for i,r in enumerate(batch[arm]):
   assert (r['h'],r['dt'],r['seed'],r['pulse'],r['noise'])==(h,d,seed,([0,.002,-.002,.02,-.02] if arm else [0,.005,-.005,.01,-.01])[i//2],[1e-6,1e-5][i%2])
for (h,d,b,seed),batch in sorted(pairs.items()):
 if len(batch)<2:continue
 for n in [1e-6,1e-5]:
  A,B=[{r['pulse']:r for r in data if r['noise']==n} for data in (batch[1],batch[0])]
  assert A[0]['readout']==B[0]['readout']
  if A[0]['readout']:
   for m in ['clean','fit','endpoint','smooth']:
    checks.extend(abs(np.array(A[0][m])-B[0][m]))
  g=[B[0],A[.002],A[-.002],B[.005],B[-.005],B[.01],B[-.01]]
  for s in [1,-1]:
   target=A[s*.02]
   for m in ['fit','endpoint','clean']:
    row=dict(seed=seed,h=h,dt=d,beta=b/100,sign=s,noise=n,method=m,k2=None,pooled2=None,pooled3=None,separate3=None)
    if all(r['readout'] for r in g+[target]):
     y=np.array([r[m] for r in g])
     y-=y[0].copy()
     truth=np.array(target['clean'])-A[0]['clean']
     row['k2']=max(abs(s*(y[5]-y[6])+2*(y[5]+y[6])-truth))
     for k in ['pooled2','pooled3','separate3']:
      row[k]=max(abs(weights[k,s]@y-truth))

     assert np.isfinite(list(row.values())[-4:]).all()
     if test:
      for k in ['k2','pooled2','pooled3','separate3']:
       checks.append(abs(row[k]-float(ref[h,d,b/100,s,n,m][k])))
    row.update(individual=None,differential=None,offset=False)
    if A[0]['readout'] and target['readout']:
     y=np.array(target['endpoint'])-A[0]['endpoint']
     row.update(individual=max(abs(y)),differential=abs(y[0]-y[1]),offset=bool(max(abs(y[0]),abs(y[1]),abs(y[0]-y[1]))<=.05))
    rows.append(row)
print(len(digests),'files',len(rows)//12,'matched targets',len(checks),'checks',max(checks,default=0))
assert max(checks,default=0)<1e-8
if test:
 assert len(rows)==288 and len(checks)==1536
 sys.exit()
if not rows:sys.exit()
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for n in [1e-6,1e-5]:
 for m in ['fit','endpoint','clean']:
  for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
   g=[r for r in rows if (r['noise'],r['method'],r['h'],r['dt'])==(n,m,h,d) and r['k2']!=None]
   if g: print(n,m,h,d,len(g),*[('%d/%.8f/%d'%(sum(r[k]<.01 for r in g),np.median([r[k] for r in g]),sum(r[k]<r['k2'] for r in g))) for k in ['k2','pooled2','pooled3','separate3']])

   u=[r for r in rows if (r['noise'],r['method'],r['h'],r['dt'])==(n,m,h,d)]
   paired=[[r for r in g if r['seed']==seed] for seed in sorted(set(r['seed'] for r in u))]
   full=[a for a in paired if len(a)==2]
   print(n,m,h,d,'total, offset passed, complete seeds, improved',len(u),sum(r['offset'] for r in u),len(full),sum(max(r['pooled2'] for r in a)<max(r['k2'] for r in a) for a in full))
