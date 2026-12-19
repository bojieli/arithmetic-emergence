from pathlib import Path
import csv,numpy as np,statistics
def key(r):return float(r['h']),float(r['dt']),int(r['seed'])
root=Path('../../round1528/onset')
refs={key(r):r for r in csv.DictReader(open(root/'summary.csv'))}
launch={key(r):[float(r['x0']),float(r['x1'])] for r in csv.DictReader(open('../../round1525/launch/summary.csv'))}
data={};rows=[];checks=[]
for f in (root/'results/1466').glob('*/*.out'):
 _,h,d,_,_,s=map(float,f.stem.split('_'))
 k=h,d,int(s)
 if k not in refs:continue
 assert k not in data
 data[k]=np.fromfile(f,dtype='<f8').reshape(60001,2)
def diff(a):return a[...,0]-a[...,1]
def rms(x):return float(np.sqrt(np.mean(x*x)))
early=slice(20000,30001);late=slice(30001,None)
for h,d in sorted({k[:2] for k in data}):
 keys=[(h,d,j) for j in range(3201,3209)]
 if not all(k in data for k in keys):continue
 X=np.array([launch[k] for k in keys])
 Y=np.stack([data[k] for k in keys])
 for j,k in enumerate(keys):
  train=np.arange(8)!=j
  A=X[train];B=Y[train].reshape(7,-1)
  coef=np.linalg.lstsq(A,B,rcond=None)[0]
  R=B-A@coef
  assert np.linalg.norm(A.T@R)<1e-9*np.linalg.norm(A.T@B)
  R=R.reshape(7,-1,2)
  target=Y[j]-(X[j]@coef).reshape(-1,2)
  checks.append(abs(rms(diff(target[30000:]))-float(refs[k]['absolute'])))
  denom=rms(diff(Y[j,late]))
  base=rms(diff(target[late]))
  row=dict(h=h,dt=d,seed=k[2],base=base,relative=base/denom)
  for label,n,op in [('one',1,lambda x:x),('two',2,lambda x:x),('pair',1,diff)]:
   P=op(R[:,early]).reshape(7,-1)
   U,s,_=np.linalg.svd(P,full_matrices=False)
   assert s[n-1]>s[0]*1e-10
   w=U[:,:n]/s[:n]
   Q=P.T@w
   assert np.max(abs(Q.T@Q-np.eye(n)))<1e-8
   alpha=Q.T@op(target[early]).ravel()
   forecast=((w@alpha)@R[:,late].reshape(7,-1)).reshape(-1,2)
   err=target[late]-forecast
   row[label+'Power']=float(sum(s[:n]**2)/sum(s**2))
   row[label+'Ratio']=rms(diff(err))/base
   row[label+'Relative']=rms(diff(err))/denom
   row[label+'Central']=rms(err[:,1])/rms(target[late,1])
  rows.append(row)
assert max(checks,default=0)<1e-9
print(len(rows),'of 24 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for h,d in sorted({key(r)[:2] for r in rows}):
  g=[r for r in rows if key(r)[:2]==(h,d)]
  for tag in ['one','two','pair']:
   vals=[r[tag+'Ratio'] for r in g]
   print(h,d,tag,min(r[tag+'Power'] for r in g),sum(v<1 for v in vals),statistics.median(vals),max(vals),next(r[tag+'Relative'] for r in g if r['seed']==3204))
