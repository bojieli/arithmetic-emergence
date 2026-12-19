import numpy as np,itertools
from scipy.optimize import brentq
F=np.array([(0,)+p for p in itertools.permutations(range(1,5))])
I=np.arange(5);U=np.roll(np.eye(5),1,axis=1)
def band(f,p,k,r):
 A=U*np.exp(1j*p)+U.T@U.T*np.exp(3j*p)
 M=(np.diag(4-2*np.cos(2*np.pi*(r*f+k)/5))-(A+A.conj().T)/2)/8
 e,V=np.linalg.eigh(M)
 t=2-2*np.cos(5*p)
 return np.sqrt(e+t/25+t*t/300),V,e
def calc(f,p,q,k,l,b):
 a,u,m=band(f,p,k,1);c,v,n=band(f,q,l,1);d,w,h=band(f,p+q,k+l,2)
 return a[0]+c[0]-d[b],(m[0]+n[0]+h[b])*np.vdot(w[:,b],u[:,0]*v[:,0])/(2*d[b])
if __name__=='__main__':
 print(band(I,0,0,1)[0])
 for ratio in [-1,1,0,-.5,.5]:
  for b in range(1,5):
   fn=lambda p:calc(I,p,ratio*p,0,0,b)[0]
   ps=np.linspace(.00001,np.pi/5,129)
   for l,h in zip(ps,ps[1:]):
    if fn(l)*fn(h)>=0:continue
    p=brentq(fn,l,h)
    for k in [0,1,2]:
     g=np.array([abs(calc(f,p,ratio*p,0,k,b)[1]) for f in F])
     print(ratio,b,k,*np.round([p,g[0],g.min(),g.max()],8))
