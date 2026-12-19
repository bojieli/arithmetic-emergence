import sys,numpy as np
from pathlib import Path
sys.path.insert(0,'../../round666/window')
from poles import mat,lookup,mix
from scipy.sparse import diags
from scipy.linalg import solve_banded
from functools import lru_cache
M=lru_cache(None)(mat)
m=.4156269377774534;b=.81765014
D=m*m+.5*b*b
q=b/m
c=1-2*q*q/(q*q-4)-4/(1-(q-1)**2)
assert abs(c+(q*q+2*q+4)/(q*(q+2)))<1e-10
def solve(u,v,w,a,h,r):
 # solve (-lap+a² Y²−w²)u=v for a closed channel
 T=diags([-1.,2.,-1.],[-1,0,1],shape=(len(r),len(r)),format='csc')/h**2
 T[0,0]+=1/h**2
 T=T+(T@T)*h*h/12+diags((a*u)**2-w*w)
 return solve_banded((2,2),np.stack([np.roll(np.pad(T.diagonal(j),(0,abs(j))),max(0,j)) for j in range(2,-3,-1)]),v)
def test(p):
 _,w,h,R,N,t=p.stem.split('_')
 f=np.load(p);core=np.load(f'../../round666/window/core_{w}_{h}_{R}.npz')
 w=float(w);h=float(h);z=complex(f['z'])
 if z.imag>.1 or int(N)!=4 or h!=1 or int(R) in (800,1500):return
 a=mix.unpack(core['A']);X=a[1][:,lookup];Y=a[0][:,lookup].mean(1)
 x=f['x'];r=f['r']
 E,U=np.linalg.eigh(M(2));V=U[:,abs(E-b*b)<1e-7]
 W=np.linalg.eigh(M(1))[1][:,:5]
 xp=(x@V.conj())@V.T;A=(X@W.conj())@W.T
 s=np.mean(xp*A.conj()**2,axis=1)
 chi=abs(s[0])/(np.mean(abs(xp[0])**2)**.5*np.mean(abs(A[0])**4)**.5)
 k=z.imag
 def amp(u):return abs(h*np.sum(u*np.sin(k*r))/k)
 # projected source for r times displacement
 ref=np.sqrt(abs(f['F'][4]/(25*k)))
 bare=amp(D*s);lead=amp(D*c*s)
 t2=2*b*b*np.mean(xp*a[-2][:,lookup]*Y[:,None],axis=1)
 v=-(2*m*m+b*b)*Y[:,None]*xp*A.conj()
 dx=solve(Y,v,w-k,m,h,r)
 t1=2*m*m*Y*np.mean(dx*A.conj(),axis=1)
 direct=amp(D*s+t1+t2)
 print(w,t,'chi %.7g ref %.5g bare %.5g lead %.5g ratio %.5g med %.5g ratio %.5g'%(chi,ref,bare,lead,lead/ref,direct,direct/ref))
if __name__=='__main__':
 print('D,c',D,c)
 for p in sorted(Path('../../round666/window').glob('pole_*.npz')):test(p)
