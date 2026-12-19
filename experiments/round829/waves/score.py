import numpy as np,sys
from functools import lru_cache
sys.path.insert(0,'../../round815/disorder')
from ensemble import fast,idx,T,b,moves,N,c
ref={}
for row in open('../../round819/relax/paths.txt').readlines()[1:]:
 t=row.split()
 L,seed,k,p,m,s=map(int,t[:6])
 if L==125 and k==6 and not p and m==0:ref[seed,s]=t[-1]
@lru_cache(None)
def metrics(path):
 p=np.frombuffer(bytes.fromhex(path),'u1')
 assert len(p)==N and (idx[:,p]==np.roll(p,-1)).any(0).all()
 d=1/np.mean(1/T[p],0)
 return [d.mean()/c**2-1,fast(d)[3],len(set(p)),d[0]]
def score(paths):return np.array(list(map(metrics,paths)))
def summary(files):
 arr={}
 for file in files:
  data=np.genfromtxt(file,dtype=None,names=True,encoding='utf8')
  print(file,'max absolute shadow drift, strain error, positive work',max(abs(data['shadowdrift'])),max(data['strainError']),max(data['work']))
  for m in sorted(set(data['mode'])):
   for t in sorted(set(data['it'])):
    r=data[(data['mode']==m)&(data['it']==t)]
    a=score(r['path']);b=score(r['sham']);z=score([ref[i,0] for i in r['seed']])
    print('mode step n accepts uphill median accepts energy lost, max lost, max drift, median kinetic, median K gap/W split/distinct/d0; wins K and W vs initial/sham, paired median Δ vs sham')
    print(m,t,len(r),sum(r['accepted']),sum(r['increases']),np.median(r['accepted']),np.median(-r['work']),max(-r['work']),max(abs(r['drift'])),np.median(r['kinetic']),np.median(a,0),np.sum(a[:,:2]<z[:,:2]-1e-12,0),np.sum(a[:,:2]<b[:,:2]-1e-12,0),np.median(a-b,0))
    if t in [125,1250]:
     u=score([ref[i,t//125] for i in r['seed']])
     print('neutral and sham median, vs neutral wins, paths unchanged',np.median(u,0),np.median(b,0),np.sum(a[:,:2]<u[:,:2]-1e-12,0),np.sum(np.all(a==z,1)))
    for dt in (8,16):
     if (dt,m,t) in arr:
      alt=arr[dt,m,t]
      print('vs',dt,'matched paths',sum(alt['path']==r['path']),'min/med/max absolute change work',np.quantile(abs(r['work']-alt['work']),[0,.5,1]))
    arr[r['hz'][0],m,t]=r
 print('initial',np.median(z,0))
if __name__=='__main__':summary(['t8.txt','t16.txt','t64.txt'])
