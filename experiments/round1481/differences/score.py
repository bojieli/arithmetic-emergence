from pathlib import Path
import json,csv,numpy as np
base=Path('../../round1376/amplitude')
old=Path('../../round1375/regression/results/1373')
x=np.array([.2,-.2,.5,-.5,1.,-1.])
weights={}
for p in [2,3,4]:
 X=np.column_stack([x>0,x<0]+[x**j for j in range(1,p+1)])
 for s in [1,-1]:
  target=np.array([0,0]+[(2*s)**j for j in range(1,p+1)])
  w=target@np.linalg.pinv(X)
  assert np.max(abs(w@X-target))<1e-11
  weights[p,s]=w
 print('degree',p,'weight norm',np.linalg.norm(w))
ref={(float(r['h']),float(r['dt']),float(r['beta']),int(r['sign']),float(r['noise']),r['method']):r['k2'] for r in csv.DictReader((base/'summary.csv').open())}
rows=[];checks=[];seen=set()
for f in sorted((base/'results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 _,h,d,_,b,seed=map(float,f.stem.split('_'))
 a=json.loads((old/f.parent.name/f.name).read_text())
 z=json.loads(f.read_text())['rows']
 for n in [1e-6,1e-5]:
  A,B=[{r['pulse']:r for r in data if r['noise']==n} for data in [a,z]]
  assert A[0]['readout']==B[0]['readout']
  g=[A[.002],A[-.002],B[.005],B[-.005],B[.01],B[-.01]]
  for s in [1,-1]:
   t=A[s*.02]
   for m in ['fit','endpoint','clean']:
    row=dict(h=h,dt=d,beta=b/100,sign=s,noise=n,method=m,k2=None,p2=None,p3=None,p4=None)
    if all(r['readout'] for r in g+[A[0],t]):
     y=np.array([r[m] for r in g])
     truth=np.array(t['clean'])-A[0]['clean']
     pred=s*(y[4]-y[5])+2*(y[4]+y[5]-2*np.array(B[0][m]))
     row['k2']=max(abs(pred-truth))
     if m!='clean':
      checks.append(abs(row['k2']-float(ref[h,d,b/100,s,n,m])))
     for p in [2,3,4]:
      row['p'+str(p)]=max(abs(weights[p,s]@(y-y[0])-truth))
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
   print(n,m,h,d,len(g),*[('%d/%.8f'%(sum(r[k]<.01 for r in g),np.median([r[k] for r in g]))) for k in ['k2','p2','p3','p4']], 'wins',sum(r['p3']<r['k2'] for r in g))
