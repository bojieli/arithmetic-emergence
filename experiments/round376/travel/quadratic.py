import numpy as np,itertools
from concurrent.futures import ProcessPoolExecutor
def run(args):
 N,dt,f=args
 x,y,z=np.indices((N,5,5)).reshape(3,-1)
 def I(a,b,c):return ((a%N)*5+b%5)*5+c%5
 nbr=[I(x+h,y,z) for h in [1,-1,3,-3]]+[I(x,y+h,z+h*np.array(f)[x%5]) for h in [1,-1]]
 def M(q):
  return (4*q-.5*sum(q[...,j] for j in nbr[:4])-sum(q[...,j] for j in nbr[4:]))/8
 def T(q):return 2*q-np.roll(q,125,axis=-1)-np.roll(q,-125,axis=-1)
 q=np.zeros((6,len(x)));q[:,0]=[1,0,.02,-.02,.01,-.01];v=q*0;r=[]
 for i in range(round(50/dt)+1):
  r.append(q[:,0].copy())
  t=T(q);F=q+.5*q*q;F[0]=q[0];F[1]=q[1]+.5*q[0]**2
  L=M(F);B=(1+q)*L;B[0]=L[0];B[1]=L[1]+q[0]*L[0]
  v-=dt*(.5 if i==0 else 1)*(B+t/25+T(t)/300)
  q+=dt*v
 return np.array(r).T
with ProcessPoolExecutor(12) as pool:
 for N,dt in [(10,.1),(80,.1),(160,.05)]:
  fs=[(0,)+z for z in itertools.permutations(range(1,5))]
  rows=list(pool.map(run,[(N,dt,f) for f in fs]))
  for f,a in zip(fs,rows):
   b=a-rows[0];linear=max(abs(b[0]));quad=max(abs(b[1]))
   err=[max(abs((b[j]+b[j+1])/(2*amp**2)-b[1])) for j,amp in [(2,.02),(4,.01)]]
   print(N,dt,''.join(map(str,f)),int(all(f[i]==(i*f[1])%5 for i in range(5))),linear,quad,*err,flush=True)
