from pulse import *
from scipy.special import spherical_jn
def free(i,n):
 m=masses[i]
 k,w=gl(n,0,.2);v=spectrum(i,k);o=np.hypot(m,c*k)
 r,d=gl(n//2,0,24)
 a=k[:,None]*r
 F=np.sinc(a/np.pi)
 grad=-k[:,None]*spherical_jn(1,a)
 T=np.arange(1025)/4
 y=np.exp(-1j*(T[:,None]-128)*(o-m))*(w*v*k/o*np.sqrt(2/np.pi))
 term=abs((y*o)@F)**2+(m*abs(y@F))**2+(c*abs(y@grad))**2
 E=term@(d*r*r)/(2*(w@v**2))
 return E
def kern(i,n):
 # p=transverse wavenumber, x=longitudinal position. Integrate k_x
 # over each half-chord in the sphere k<=.2.
 m=masses[i]
 z,d=gl(n,0,np.pi/2)
 p=.2*np.sin(z)
 dp=d*.2*np.cos(z)
 q,w=gl(2*n,-1,1)
 qmax=.2*np.cos(z)
 k=qmax[:,None]*q
 a=np.hypot(k,p[:,None])
 o=np.hypot(c*a,m);M2=m*m+(c*p)**2
 b=m*m/M2
 y=np.sqrt(2/np.pi)/2*w*qmax[:,None]*spectrum(i,a)/(a*o)
 return m,p*dp,k,y,o,b,M2
def total(par,r,u,N):
 m,d,k,y,o,b,M2=par
 # Evaluate only within front via free energy current identity.
 z,w=gl(N,0,32);z=np.r_[z,64-z];w=np.r_[w,w]
 x=c*u-96-z
 D,rho=pulse((z+96)/c,r,0)
 a=(rho[:,None]**2-1)*b
 e=[]
 for l in range(0,len(x),16):
  sl=slice(l,l+16)
  Y=y*np.exp(1j*(k*x[sl,None,None]-o*(u-128)-.5*D[sl,None,None]*(o+c*k)*b[:,None]))
  H=abs(Y.sum(axis=-1))**2
  Z=abs((Y*(o+c*k)).sum(axis=-1))**2
  e.extend(np.sum(d*a[sl]*((1+a[sl])*Z+M2*H),axis=1))
 return 1+w@e/8
def sphere(par,r,u,n,L):
 m=par[0];k,p,o,y=par[1:]
 disp=c*path(r,0)[round(u*4)]
 if u*4!=round(u*4):
  for _ in range(4):
   D,rho=pulse(u-disp/c,r,0);disp-=(2*disp-c*D)/(1+rho*rho)
 left,right=disp-24,disp+24
 cuts=sorted([left,right]+[c*u-z for z in (96,128,160) if left<c*u-z<right])
 x,w=np.concatenate([np.array(gl(n,l,h)) for l,h in zip(cuts,cuts[1:])],axis=1)
 D,rho=pulse(u-x/c,r,0)
 A=(rho**2-1)[:,None,None]/2
 H=m*m/(o-c*k)
 V=y*np.exp(1j*(k*x[:,None,None]-o*(u-128)-D[:,None,None]*H/2))
 g,b=gl(L)
 R=np.sqrt(np.maximum(0,24**2-(x-disp)**2))
 Z=R[:,None]*g
 E=np.zeros_like(Z)
 for j in range(len(x)):
  B=j0(Z[j,:,None,None]*p)
  P=V[j]
  U=A[j]*H
  f,ft,fx=np.array([P,P*(o+U),P*(c*k+U)]).reshape(3,-1)@B.reshape(L,-1).T
  fr=j1(Z[j,:,None,None]*p).reshape(L,-1)@(c*p*P).ravel()
  E[j]=(m*rho[j]*abs(f))**2+abs(ft)**2+abs(fx)**2+abs(fr)**2
 return .25*(w*R)@(Z*E)@b
def run(i,r,n,grid,times):
 a,b,l,h=grid
 par=kern(i,n)
 pk=(masses[i],*packet(i,n,b))
 rows=[]
 for u in times:
  e=total(par,r,u,h)
  loc=sphere(pk,r,u,a,l)
  rows.append(dict(i=i,r=r,t=u,n=n,total=e,local=loc,ratio=loc/e))
 return rows
if __name__=='__main__':
 fr=[]
 for i in range(2):
  for n in [32,48,72]:
   y=free(i,n)
   fr.extend(dict(i=i,n=n,t=j/4,ratio=v) for j,v in enumerate(y))
   print(i,n,y.min(),y.max(),flush=True)
 save('free',fr)
 rows=[]
 for i in range(2):
  for r in [.8,1.25]:
   for n,grid,times in [(22,(11,13,7,10),range(0,257,2)),(32,(16,18,10,16),range(0,257,8))]:
    z=run(i,r,n,grid,times)
    rows.extend(z)
    print(i,r,n,min(z,key=lambda y:y['ratio']),max(z,key=lambda y:y['ratio']),flush=True)
 save('energy',rows)
