import numpy as np
from scipy.interpolate import PchipInterpolator
from pathlib import Path
dirs={1114:'transfer',1123:'timestep',1124:'overtone',1128:'width',1126:'axial'}
def phase(i,n,k):
 f=Path('../../round'+str(i))/dirs[i]/'compact'/(n+'-modes.npz')
 a=np.load(f)['nominal']
 j=0 if k==1 else 5
 p=-np.unwrap(np.angle(a[:,j]+1j*a[:,j+1]))
 assert len(p)==8001 and np.min(np.diff(p))>0 and np.max(np.diff(p))<np.pi
 return p-p[0]
def age(r,x):
 y=PchipInterpolator(r,np.arange(len(r)),extrapolate=False)(x)
 assert np.isfinite(y).all()
 return y
def score(a,v=.3):
 g=np.sqrt(1-v*v); L=int(np.ceil(1000/g));f=np.zeros(4);total=0
 best=(-1.,)
 for i in range(2000,8001-L):
  z=1e6*(a[i+L:]-a[i])/(g*np.arange(L,8001-i))
  k=abs(z).argmax()
  best=max(best,(float(abs(z[k])),float(z[k]),i,int(i+L+k)))
  total+=len(z)
  for j,q in enumerate([2,25,100,500]):f[j]+=np.count_nonzero(abs(z)>q)
 val,i,j=best[1:]
 assert abs(val-1e6*(a[j]-a[i])/((j-i)*g))<1e-8
 print('full',1e6*(a[-1]-a[2000])/(6000*g),'peak',val,i,j,'over',f.astype(int).tolist(),'total',total)
def compare(A,B,v=.3):
 t=np.arange(8001)*np.sqrt(1-v*v)
 a,b=age(*A),age(*B)
 for name,y in [('light',a-t),('heavy',b-t),('pair',b-a)]:
  print(name,end=' ');score(y,v)
 return b-a
def traces(i,k,prefix=''):
 return np.array([phase(i,prefix+n,k) for n in ['rest','axial']])
if __name__=='__main__':
 a=traces(1114,1);b=np.array([phase(1124,n,2) for n in ['coarserest','coarse']])
 A=traces(1123,1);B=traces(1124,2)
 print('coarse');u=compare(a,b)
 print('fine');w=compare(A,B)
 print('Richardson');z=compare((4*A-a)/3,(4*B-b)/3)
 print('mixing discrepancy');score(z-(4*w-u)/3)
 if Path('../../round1128/width/compact/rest-modes.npz').exists() and Path('../../round1128/width/compact/axial-modes.npz').exists():
  print('wide');compare(A,traces(1128,2))
