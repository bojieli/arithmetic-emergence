import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BarycentricInterpolator
B=.95;c=np.sqrt(B);v=c/np.sqrt(5);m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
gamma=np.sqrt(1.25);h=.5;A=.009208151015845567;om=.8/h
X=np.arange(-160,160,h);theta=2*np.pi*np.arange(5)[:,None]/5+m*X/(2*c)
env=A*np.exp(-.5*gamma**2*X**2/144)
x=env*np.cos(theta);u=gamma*m*env*np.sin(theta)+x*(gamma**2*v*X/144)
def D(x):return (np.roll(x,-1,0)-x)/np.sqrt(8)
def Dt(x):return (np.roll(x,1,0)-x)/np.sqrt(8)
def G(x):return (np.roll(x,-1,1)-x)/h
def Gt(x):return (np.roll(x,1,1)-x)/h
def check(edge):
 def f(t,r):
  x,u,y,p=r.reshape(4,5,-1)
  g=G(x)
  return np.array([u,-Gt(g*(B+Dt(y)))-.5*(1+x)*Dt(D(x*(2+x))),om*p+edge*D(g*G(u)),-om*y]).ravel()
 y0=np.array([x,u,0*x,0*x]).ravel()
 t=np.arange(241)*.25
 sol=solve_ivp(f,(0,60),y0,method='DOP853',t_eval=t,rtol=1e-11,atol=1e-15)
 assert sol.success
 q=(np.exp(-2j*np.pi*np.arange(5)/5)/5)@sol.y[:x.size].reshape(5,-1)
 q=q.reshape(len(X),-1).T
 def probe(a,w):
  k=int((w+160)/h);return BarycentricInterpolator(X[k-4:k+6],a[k-4:k+6])(w)
 z=np.array([probe(a,v*b) for a,b in zip(q,t)])
 P=-np.unwrap(np.angle(z))
 ref=np.load(f'data/h1_A1_1_{edge}_8.npz')['q']
 return P,-np.unwrap(np.angle(ref[:,1]+1j*ref[:,2]))
a,b=check(0);c1,d=check(1)
print('max DOP853 minus split phase',max(abs(a-b)),max(abs(c1-d)))
print('edge phase shift DOP853, split, max residual',max(abs(c1-a)),max(abs(d-b)),max(abs(c1-a-d+b)))
assert max(abs(c1-a-d+b))<1e-9
