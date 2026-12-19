from pathlib import Path
import csv,json,numpy as np
ref={(float(r['h']),float(r['dt']),float(r['beta']),int(r['sign']),float(r['noise'])):float(r['p3']) for r in csv.DictReader(open('../../round1481/differences/summary.csv')) if r['method']=='clean'}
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
checks=[];seen=set();rows=[]
for f in sorted(Path('results/1376').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 _,h,d,_,b,seed=map(float,f.stem.split('_'))
 a=json.loads((Path('../../round1375/regression/results/1373')/f.parent.name/f.name).read_text())
 z=json.loads(f.read_text())
 orig=json.loads((Path('../../round1376/amplitude/results')/f.parent.name/f.name).read_text())['rows']
 for n in [1e-6,1e-5]:
  A,B,C=[{r['pulse']:r for r in data if r['noise']==n} for data in [a,z,orig]]
  assert set(B)==set(C) and len(B)==5
  assert B[0]['readout']==C[0]['readout']
  for t in B:
   if B[t]['readout']:
    for m in (['clean'] if t else ['clean','fit','endpoint','smooth']):
     checks.extend(abs(np.array(B[t][m])-C[t][m]))
  g=[B[0],A[.002],A[-.002],B[.005],B[-.005],B[.01],B[-.01]]
  for s in [1,-1]:
   target=A[s*.02]
   for m in ['fit','endpoint','clean']:
    row=dict(h=h,dt=d,beta=b/100,sign=s,noise=n,method=m,k2=None,pooled2=None,pooled3=None,separate3=None)
    if all(r['readout'] for r in g+[target]):
     y=np.array([r[m] for r in g])
     y-=y[0].copy()
     truth=np.array(target['clean'])-A[0]['clean']
     row['k2']=max(abs(s*(y[5]-y[6])+2*(y[5]+y[6])-truth))
     for k in ['pooled2','pooled3','separate3']:
      row[k]=max(abs(weights[k,s]@y-truth))
     if m=='clean':checks.append(abs(row['separate3']-ref[h,d,b/100,s,n]))
     assert np.isfinite(list(row.values())[-4:]).all()
    rows.append(row)
print(len(seen),'of 24 batches',len(checks),'checks',max(checks))
assert max(checks)<1e-8
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for n in [1e-6,1e-5]:
 for m in ['fit','endpoint','clean']:
  for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
   g=[r for r in rows if (r['noise'],r['method'],r['h'],r['dt'])==(n,m,h,d) and r['k2']!=None]
   if g: print(n,m,h,d,len(g),*[('%d/%.8f/%d'%(sum(r[k]<.01 for r in g),np.median([r[k] for r in g]),sum(r[k]<r['k2'] for r in g))) for k in ['k2','pooled2','pooled3','separate3']])
