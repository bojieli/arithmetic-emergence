from calc import *
from scipy.integrate import solve_ivp
def run(d,u):
 x=np.fromfile(f'data/u{u}d{d}.bin',complex)
 assert len(x)==80101
 return x
def flat(d):
 I=np.eye(5)
 def K(k):return (2*I-np.roll(I,k,0)-np.roll(I,-k,0))/8
 H=np.array([(1-u)*K(1)+u*K(2)/phi**2 for u in weights])
 def f(t,y):
  X,P=y.reshape(2,-1,5)
  return np.r_[P.ravel(),(-.5*X*np.einsum('ijk,ik->ij',H,X*X)).ravel()]
 a=.009208151015845567/d*np.exp(-50/70**2)
 theta=2*np.pi*np.arange(5)/5
 y=np.tile(np.array([1+a*np.cos(theta),m*a*np.sin(theta)])[:,None,:],(1,len(weights),1))
 r=solve_ivp(f,[0,1000],y.ravel(),method='DOP853',rtol=2e-12,atol=1e-14,t_eval=np.arange(1001))
 assert r.success
 return (np.fft.fft(r.y.reshape(2,len(weights),5,-1)[0],axis=1)[:,1,:]/5)
def compare(X,h):
 p=-np.unwrap(np.angle(X),axis=1)
 a=m/2*np.trapezoid(abs(X[0])**2,dx=h)
 for u,y in zip(weights[1:],p[1:]):
  e=y[-1]-p[0,-1]
  b=(C(u)-C(0))*a
  print(u,'obs,pred,ratio,scaled',e,b,e/b,e*d*d)
weights=[0,.125,.625,1]
for d in [8,4,2,1]:
 if d==8:
  print('uniform',d,flush=True);compare(flat(d),1.)
 X=np.array([run(d,u) for u in weights])
 for T in [1000,8000]:
  print('local',d,T)
  compare(X[:,:T*10+1],.1)
