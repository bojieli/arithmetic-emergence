import numpy as np
from scipy.interpolate import RectBivariateSpline
d=np.load('kernel.npz')
P=RectBivariateSpline(d['log'],d['t'],d['p'].T)
m=np.sqrt(.17274575140626303)
def phase(a,b,v,w,t):
 beta=v/a;g=1/np.sqrt(1-beta**2)
 rho=(g+1)**2/(4*g)
 beff=b*b+(b*b-a*a)*g*g*beta*beta/3
 L=a*a*beff/rho
 rate=(m-w)/abs(float(d['mu']))*a*a/L**2
 lam=np.log(g)/3-np.log(L)
 assert np.abs(lam)<=.22 and t[-1]*rate/g<=200
 theta=m*t/g-P(lam,t*rate/g)[0]
 return np.polyfit(t,theta,1)[0]
def weight(a,b,v,w,t):
 return np.log(phase(a,b,v,w,t)/phase(a,b,0,w,t)/np.sqrt(1-(v/a)**2))
cases=[('mixed',.394591845,.02,[.434542,.435076],[.419812,.450099],[.419571,.450346]),('weak',.407,.02,[.442051,.442171],None,None),('red strong',.394591845,.01,[.43499,.43527],[.427589,.442741],[.427458,.442881]),('red weak',.407,.01,[.442199,.442262],[.434427,.450094],[.434389,.450121])]
for name,w,e,v0,v1,v2 in cases:
 for start in (200,400):
  t=np.arange(start,2051);r=[]
  for (x,y),vs in zip([(0,1),(1,0),(1,1)],[v0,v1,v2]):
   if vs is None:continue
   lo,hi=[weight(1+x*u,1+y*u,v,w,t) for v,u in zip(vs,[-e,e])]
   r.append(round(5e5*(hi-lo),3))
  print(name,start,*r)
