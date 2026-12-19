from axis import *
# spatial shape W,x,z. y independent. d=2,h=.5
N=110
A=np.arange(N)[:,None,None];Z=np.arange(5)[None,None,:]
U=np.roll(np.eye(5),1,axis=1)
L=np.zeros((25,25))
for j in range(25):
 q=np.eye(25)[j].reshape(5,5)
 L[:,j]=((4*q-np.roll(q,1,0)-np.roll(q,-1,0)-q[np.arange(5)[:,None],(Z[0]+np.arange(5)[:,None])%5]-q[np.arange(5)[:,None],(Z[0]-np.arange(5)[:,None])%5])/8).ravel()
kgrid=2*pi*np.fft.rfftfreq(N)
M=sum(float(a)*np.sin(i*kgrid/2)**2/2 for i,a in w.items())[:,None,None]
def g(q):
 b=np.roll(q,-5,0)
 return (b-q)/5,(2*q-b-np.roll(q,5,0))/np.sqrt(300)
def rhs(Y):
 q,P=Y;t=np.tanh(q);c=np.exp(t+.5*t*t)
 u=np.tanh(4*t);v=np.exp(.5*u)
 a,b=g(q)
 f=q.reshape(N,25)@L
 f=f.reshape(q.shape)+np.fft.irfft(M*np.fft.rfft(q,axis=0),n=N,axis=0)
 f+=v*(1-u*u)*(1-t*t)*(a*a+b*b)
 f+=(np.roll(v*a,5,0)-v*a)/5+g(v*b)[1]
 return np.array([c*P,-c*f])
def run(j,eps,dt):
 k=2*pi*j/N
 m=bands(1)[0];omega=np.sqrt(m*m+symbol7(k));out=np.sqrt(bands(2)[4]**2+symbol7(2*k))
 a=np.linalg.eigh(H(1))[1][:,0]
 b=np.linalg.eigh(H(2))[1][:,4]
 phase=np.exp(1j*(k*A+2*pi*Z/5))
 field=phase*a[None,:,None]
 test=phase.conj()**2*b[None,:,None]/(5*N)
 factor=(b@(a*a))*(-3*omega**2-rows(k)@rows(k)-2*rows(2*k).conj()@rows(k))
 Y=2*eps*np.array([field.real,omega*field.imag])
 for n in range(1,round(160/dt)+1):
  f=rhs(Y);u=rhs(Y+dt/2*f);v=rhs(Y+dt/2*u);l=rhs(Y+dt*v)
  Y+=dt/6*(f+2*(u+v)+l)
  if n%round(40/dt):continue
  t=n*dt
  # physical velocity q'=exp(A)P, initial P only first harmonic.
  # first-order q_t amplitude -iω, hence initial second-order q_t amplitude -iω times overlap
  st=np.tanh(Y[0]);vel=np.exp(st+.5*st*st)*Y[1]
  obs=np.sum(test*(vel-1j*out*Y[0]))*np.exp(1j*out*t)/eps**2+1j*omega*(b@(a*a))
  pred=factor*np.expm1(1j*(out-2*omega)*t)/(1j*(out-2*omega))
  print('mode',j,'eps',eps,'dt',dt,'time',t,'abs',abs(obs),abs(pred),'relative',abs(obs-pred)/abs(pred),flush=True)
for trial in [(7,.0002,.1),(7,.0001,.1),(7,.0001,.05),(6,.0001,.1),(8,.0001,.1)]:run(*trial)
