from probe import *
def clock(div,moving):
 h=.5;om=.8/h;dt=h/div
 v=moving*np.sqrt(.95/5);gamma=1/np.sqrt(1-v*v/.95)
 m=np.sqrt((1-np.cos(2*np.pi/5))/4)
 theta=np.arange(5)*2*np.pi/5
 x=np.arange(-320,320)[:,None]*h
 phase=theta+gamma*v*m*x/.95
 env=.009208151015845567*np.exp(-.5*(x*gamma/12)**2)
 X=1+env*np.cos(phase);w=env*gamma*m*np.sin(phase)+v*gamma**2*x/144*(X-1)
 D=lambda x:(np.roll(x,-1,axis=-1)-x)/np.sqrt(8.)
 adj=lambda x:(np.roll(x,1,axis=-1)-x)/np.sqrt(8.)
 grad=lambda x:(np.roll(x,-1,axis=0)-x)/h
 def rhs(X,w,z,p):
  g=grad(X);Y=z+.5*D(g*g)
  flux=g*(.95+adj(Y))
  return w,(flux-np.roll(flux,1,axis=0))/h-.5*X*adj(D(X*X)),om*p,-om*Y
 state=(X,w,-.5*D(grad(X)**2),0*w)
 for i in range(60*div):
  a=rhs(*state)
  b=rhs(*(x+dt/2*y for x,y in zip(state,a)))
  c=rhs(*(x+dt/2*y for x,y in zip(state,b)))
  d=rhs(*(x+dt*y for x,y in zip(state,c)))
  state=tuple(x+dt/6*(i+2*j+2*k+l) for x,i,j,k,l in zip(state,a,b,c,d))
 offset=round(30*v/h)+320
 sl=slice(offset-40,offset+41)
 XX,ww,zz,pp=[x[sl][:,V[:,0]] for x in state]
 print('time30',div,moving,'center',offset,'amplitude',abs(np.mean((XX[40]-1)*np.exp(-2j*np.pi*V[:,0]/5)))*2,flush=True)
 return XX,ww,np.stack([zz,0*zz],1)[None,None],np.stack([pp,0*pp],1)[None,None]
from local import local
for moving in [0,1]:
 for div in [8,16]:local(.5,1,4,evolved=clock(div,moving))
