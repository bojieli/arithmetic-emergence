from radial import *
from scipy.integrate import solve_ivp
def coeff(kind,h=.25,background=True,w=None,profile=None):
 r,A,G,U,ws=profiles(kind,h) if profile is None else profile
 if w is None:w=ws
 a=1-U if background else np.ones_like(U)
 bands=np.zeros((3,len(r)),complex)
 bands[0]=bands[2]=-B/h**2
 sh=r*a*A*A
 sc=8*w[0]*sum((r*A)**2)
 def H(ev,om):
  bands[1]=2*B/h**2+ev*a*a-om**2
  if om*om>ev:bands[1]-=1j*.12*np.maximum(0,(r-r[-1]*.55)/(.45*r[-1]))**3
  return sh@solve_banded((1,1),bands,sh)/sc
 mA=m2[0];mB=(1-np.cos(4*np.pi/5))/4
 S=(2*mA+mB)**2
 s=.5*mB*sum((r*A*A)**2)/sc-.5*S*H(mB,2*w[0])
 d=mB*sum((r*A*A)**2)/sc-S*H(mB,0)-(2*mA)**2*H(0,2*w[0])
 return s,d
def spin(t,split,sd):
 def f(x,y):
  a,b=y
  q=split(x)
  s,d=sd(x)
  norm=(abs(a)**2+abs(b)**2)
  return -1j*np.array([.5*q*b+a*(s*abs(a)**2+d*abs(b)**2)/norm,.5*q*a+b*(d*abs(a)**2+s*abs(b)**2)/norm])
 a,b=solve_ivp(f,[0,t[-1]],np.array([1+0j,0j]),t_eval=t,rtol=1e-9,atol=1e-11).y
 z=-np.unwrap(np.angle((a+b)/(a-b)))
 return z,abs(b)**2/(abs(a)**2+abs(b)**2)
if __name__=='__main__':
 t=np.arange(6145)/2
 for kind in ['gauss','ground']:
  q=sum(propagated(kind).values());s,d=coeff(kind)
  a,b=spin(t,lambda x:q,lambda x:(s,d))
  print(kind,s,d,(s-d)/q)
  print(a[::512],b[::512])
