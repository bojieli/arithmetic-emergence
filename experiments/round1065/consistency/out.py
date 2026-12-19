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
def new(q,j,n):
 e=.008
 T=1080 if n==970 else 960
 base='970/coast' if n==970 else '1062/bound'
 f=f'../../round{base}/high_{q}200_.04_{T}_2'
 b='863/third' if q=='p' else '860/memory'
 a=np.load(f'../../round{b}/isolated_{q}200_.04_1080_2.npy')[:,1]
 z=np.load(f+'.npy')[:,1]
 t=np.arange(T+1);I=window(T)
 y,H,_=record(a,z,np.zeros(len(z)),t)
 U=np.c_[y-t,y-t+.046*H[:,2]]
 assert np.isfinite(U[I]).all()
 rec=np.loadtxt(f+'.txt').reshape(-1,2,3,10)[:,0,j]
 x=trend(rec[:,3]/c,rec[:,6])/e
 v=savgol_filter(x,45,4,deriv=1)
 if n==970:G=profile(T)[0]
 else:
  G=np.zeros(T+1)
  for tau,w in [(240,1),(450,-2),(660,1)]:
   s=np.clip(.5+(t-tau)/200,0,1)
   G+=w*30*s*s*(1-s)**2/200
 V=integ(np.c_[-x*G,-.5*v*v],axis=0,initial=0)[I].mean(0)
 M=np.array([extract(q,d,e,j,dt=None)[3:5] for d in [720,960]])
 A=np.array([read(q,d,e) for d in [720,960]])@[1,.046]
 qk=np.linalg.solve(M,A)
 measured=U[I].mean(0)*1e6
 pred=np.array([V.sum(),V@qk])*64
 print(n,q,j,'raw fixed',measured,'unit joint',pred,'error %',100*(measured[1]/pred-1),'pass',abs(measured[1]/pred-1)<.01)
for n in [970,1062]:
 for j in [1,0,2]:
  for q in 'lmp':
   try:new(q,j,n)
   except FileNotFoundError:print(n,q,'pending')
