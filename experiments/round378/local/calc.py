from bands import band
import numpy as np
from concurrent.futures import ProcessPoolExecutor
def packet(f,N,S,sign):
 j0=sign*(N//165*4);d=np.arange(-int(5*N/(2*np.pi*S)),int(5*N/(2*np.pi*S))+1)
 j=j0+d;p=2*np.pi*j/N
 k=(1-sign)//2
 cells=[band(f,z,k,1) for z in p]
 w=np.array([x[0][0] for x in cells]);m=np.array([x[2][0] for x in cells])
 u=np.array([x[1][:,0] for x in cells])
 phase=u@u[len(u)//2].conj()
 u*=np.conj(phase/abs(phase))[:,None]
 a=np.exp(-.5*(S*2*np.pi*d/N)**2)
 a/=np.linalg.norm(a*w)
 return j,w,m,u*a[:,None]
def response(d,nu,t):
 # integral of sin(d(t-s))/d against exp(-i nu s)
 def J(x):return t*np.exp(-.5j*x*t)*np.sinc(x*t/(2*np.pi))
 a=np.exp(1j*d*t)*J(nu+d);b=np.exp(-1j*d*t)*J(nu-d)
 return (a-b)/(2j*d),(a+b)/2
def calc(args):
 name,N,S,T=args;f=np.array(list(map(int,name)))
 packs=[packet(f,N,S,j) for j in (1,-1)]
 t=np.linspace(T/2,T,21)[None,None,:];tot=np.zeros((3,5));zero=0
 for k in range(3):
  j,w,m,u=packs[k//2];l,v,h,y=packs[(k+1)//2]
  for n in range(len(j)+len(l)-1):
   idx=np.arange(max(0,n-len(l)+1),min(n+1,len(j)));idy=n-idx
   out=j[0]+l[0]+n
   d,V,b=band(f,2*np.pi*out/N,k,2)
   C=((u[idx]*y[idy])@V.conj())*(m[idx,None]+h[idy,None]+b[None,:])*(1 if k==1 else .5)
   X,Y=response(d[None,:,None],(w[idx]+v[idy])[:,None,None],t)
   Q=(C[:,:,None]*X).sum(0);P=(C[:,:,None]*Y).sum(0)
   energy=(abs(P)**2+abs(d[:,None]*Q)**2).mean(axis=1)/(N//5)/16
   tot[k]+=energy
   if k==1 and out==0:zero=energy[4]
 return [name,N,S,T,tot[1,4],tot[1].sum(),tot.sum(),zero,*tot.flatten()]
if __name__=='__main__':
 tasks=[(name,N,S,T) for name in ['01234','01324','01243','03124'] for S in [20,40,80,160] for N,T in sorted(set([(2640,160),(5280,160),(2640,4*S)]))]
 with ProcessPoolExecutor(12) as pool:
  for r in pool.map(calc,tasks):print(*r,flush=True)
