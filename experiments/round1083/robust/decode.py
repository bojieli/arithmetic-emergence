import numpy as np,csv
from pathlib import Path
def matched(a,b,e):
 a,b=np.sort(a),np.sort(b)
 i=j=s=0
 while i<len(a) and j<len(b):
  if a[i]<b[j]-2*e-1.e-10:i+=1
  elif b[j]<a[i]-2*e-1.e-10:j+=1
  else:i+=1;j+=1;s+=1
 return s
with open('outcomes.csv','w') as f,open('adversary.csv','w') as g:
 w=csv.writer(f);v=csv.writer(g)
 w.writerow('N e retained truth trials native_only alternative_unique alternative_multiple ambiguous abstain'.split())
 v.writerow('N e rival fullgap first_shared second_shared min_erasures_per_band'.split())
 for n in [125,625]:
  names=sum([open(f'{k}{n}.txt').read().split() for k in ['bank','held']],[])
  b=np.concatenate([np.load(f'{k}{n}.npy') for k in ['bank','held']])
  for p in sorted(Path('locked').glob(f'{n}_*.npy')):
   d=np.load('draw/'+p.stem+'.npz');m=d['obs'].shape[2];e=float(d['e'])
   z=np.load(p);y=np.load('private/'+p.name)
   for i,name in enumerate(names):
    q=z[y==i];a=q[:,0];u=q[:,1:].sum(1)
    if i<q.shape[1]:assert np.all(q[:,i])
    w.writerow([n,e,m,name,len(q),sum(a&(u==0)),sum((~a)&(u==1)),sum((~a)&(u>1)),sum(a&(u>0)),sum((~a)&(u==0))])
    if m==n and i:
     t=[matched(x,h,e) for x,h in zip(b[0],b[i])]
     v.writerow([n,e,name,round(np.max(abs(np.sort(b[0])-np.sort(b[i]))),8),t[0],t[1] if n==625 else '',n-min(t)])
