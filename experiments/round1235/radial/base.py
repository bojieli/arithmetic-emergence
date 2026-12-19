import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre
from functools import lru_cache
c=np.sqrt(.95)
S5=np.roll(np.eye(5),1,axis=1)
mc=np.sqrt(np.linalg.eigvalsh((np.diag(4-2*np.cos(2*np.pi*np.arange(5)/5))-S5-S5.T)/8)[0])
masses=[np.sqrt((1-np.cos(2*np.pi/5))/4),mc]
R=24
def quad(n,K):
 x,w=roots_legendre(n)
 return .5*K*(x+1),.5*K*w
def gram(k,w,m):
 omega=np.sqrt(m*m+c*c*k*k)
 x=k[:,None]
 f=R*np.sinc(R*(x-k)/np.pi)
 g=R*np.sinc(R*(x+k)/np.pi)
 s=np.sqrt(w[:,None]*w)/np.pi
 V=(f-g)*s
 d=np.sin(R*k)
 Q=(m*m*V+c*c*s*(x*k*(f+g)-2/R*np.outer(d,d)))/(omega[:,None]*omega)
 return omega,Q,V
def local(omega,Q,V,t,odd):
 z=t*omega
 a=np.cos(z);b=np.sin(z)
 if odd:a,b=b,a
 return Q*np.outer(a,a)+V*np.outer(b,b)
def top(M):
 e,g=eigh(M,subset_by_index=[len(M)-1,len(M)-1])
 return e[0],g[:,0]
def values(omega,Q,V,t,v,odd):
 z=t[:,None]*omega
 a=np.cos(z)*v;b=np.sin(z)*v
 if odd:a,b=b,a
 return np.sum(a*(a@Q)+b*(b@V),axis=1)
def trial(m,K,n,odd,I=80):
 k,w=quad(n,K);o,Q,V=gram(k,w,m)
 t=np.linspace(0,128,257);M=local(o,Q,V,128,odd)
 best=-1
 for j in range(I):
  ev,v=top(M)
  F=values(o,Q,V,t,v,odd)
  f=F.min()
  if f>best:
   best=f;out=(v,F)
  if f>.501 or ev-f<1e-6:break
  a=1/(j+2)
  M=(1-a)*M+a*local(o,Q,V,t[F.argmin()],odd)
 return best,ev,j,out
if __name__=='__main__':
 for m in masses:
  for K,n in [(.2,48),(.4,80),(.8,128),(1.6,208)]:
   for odd in [False,True]:
    a,b,j,(v,f)=trial(m,K,n,odd)
    print(m,K,n,odd,j,a,b,f[::32],flush=True)
