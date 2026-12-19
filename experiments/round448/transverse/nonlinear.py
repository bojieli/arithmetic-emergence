import run
from run import *
om,dt,eps=map(float,sys.argv[3:])
X=at(om)
u=run.cur['u']
# w, xz, radius
X=np.tile(X.T[None],(5,1,1))
p=om*(J25@X)
X+=eps*np.cos(2*np.pi*np.arange(5)/5)[:,None,None]*np.sqrt(2)*np.cos(4*np.pi*zz/5)[None,:,None]*u[:,xx].T[None]
Mw=(2*np.eye(5)-U5-U5.T)/8
proj=(I25+T25)/2
K=sp.diags(1/G.w)@G.Ku
kdiff=(G.Ku-G.KY)[-1,-1]/G.w[-1]
def acc(x):
 sq=x*x
 pot=L0@sq+(Mw@sq.reshape(5,-1)).reshape(x.shape)
 a=-.5*(proj@(x*pot))
 a-=(K@(x-1).reshape(-1,G.n).T).T.reshape(x.shape)
 a[:,:,-1]+=kdiff*(x[:,:,-1].reshape(5,5,5).mean((0,2))[xx]-1)[None]
 return a
def measure(x):
 d=x-x.mean(0)
 return np.sqrt(np.sum(d*d*G.w)/125)
p+=dt/2*acc(X)
for k in range(round(150/dt)+1):
 if k%round(2/dt)==0:print(k*dt,measure(X),flush=True)
 X+=p*dt
 p+=dt*acc(X)
