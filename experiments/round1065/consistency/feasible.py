import sys
sys.path.insert(0,'../../round1058/action')
from test import *
from bound import upper
sys.path.insert(0,'../../round1030/moving')
from apply import record
def read(q,T,e):
 n='945/impulse' if T==720 else '947/reunion'
 b='863/third' if q=='p' else '860/memory'
 law='high' if e==.008 else 'low'
 a=np.load(f'../../round{b}/isolated_{q}200_.04_1080_2.npy')[:,1]
 z=np.load(f'../../round{n}/{law}_{q}200_.04_{T}_2.npy')[:,1]
 y,H,_=record(a,z,np.zeros(len(z)),np.arange(T+1))
 return np.c_[y-np.arange(T+1),H[:,2]][window(T)].mean(0)/e**2
def interval(rows):
 l,h=-np.inf,np.inf
 for x,y in rows:
  if y>0:h=min(h,-x/y)
  elif y<0:l=max(l,-x/y)
  elif x>0:return np.array([np.inf,-np.inf])
 return np.array([l,h])
def trial(j,e):
 allrows=[];direct=[]
 for q in 'lmp':
  x=np.array([extract(q,T,e,j,dt=None) for T in [720,960]])
  p=x[0,0]
  a=np.array([read(q,T,e) for T in [720,960]])
  V=x[:,3:5];u,k=np.linalg.solve(V,a)
  unit=np.array([1.,0.])
  rows=[k-1.01*unit,.99*unit-k,u-(p+.01)*k,(p-.01)*k-u]
  limit=a[1]-upper(e)/e**2*unit
  d=[s*(A-v*unit)-.01*abs(v)*unit for A,v in zip(a,V.sum(1)) for s in [-1,1]]
  allrows+=rows+[limit];direct+=d+[limit]
  U,K=np.array([u,k])@[1,.046]
  print(q,'fixed q,k,gap',U,K,U/K-p,'stationary',interval(rows),'ceiling',interval([limit]),'direct',interval(d))
 print('pooled',j,e,'with bound',interval(allrows),'direct',interval(direct),'joint',interval(allrows+direct))
 return allrows,direct
R=[];D=[]
for j in [1,0,2]:
 for e in [.008,.004]:
  r,d=trial(j,e);R+=r;D+=d
print('global',interval(R),interval(D),interval(R+D))
