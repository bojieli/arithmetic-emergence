from pathlib import Path
src=Path('run.py').read_text().split('aList=')[0]
src=src.replace('force=M@q','v*=np.exp(gamma*t)\n force=M@q').replace('v*(1-l*l)*(1-t*t)*g2','v*(1-l*l+gamma/2)*(1-t*t)*g2')
exec(src)
def potential(q):
 t=np.tanh(q)
 v=np.exp(.5*np.tanh(4*t)+gamma*t)
 return .5*np.mean(q*(M@q)+v*sum((g@q)**2 for g in G))
def Q(q):
 t=np.tanh(q[:,None]*(x+1)*.5)
 return (np.exp(-t-.5*t*t)@b)*.5*q
def turn(q,angle):
 r=np.array([0,1,2,-2,-1])
 target=np.fft.ifft(np.fft.fft(Q(q).reshape(-1,5),axis=1)*np.exp(-1j*angle*r),axis=1).real.ravel()
 y=q.copy()
 for i in range(4):
  t=np.tanh(y)
  y+=np.exp(t+.5*t*t)*(target-Q(y))
 return potential(y)
for mode,gamma in [('base',0),('symmetric',1),('broken',np.cos(2*np.pi*Z.ravel()/5))]:
 tor=[];diff=[]
 for n in range(10):
  rng=np.random.default_rng(177+n)
  def pair(r):
   z=rng.normal(size=(2,200,1,2))
   phi=2*np.pi*r*np.arange(5)/5
   return (z[...,0]*np.cos(phi)+z[...,1]*np.sin(phi)).ravel()
  u,v=pair(1),pair(2)
  tmp=[]
  for a in [.08,.04,.02,.01,.005]:
   state=a*u+a*a*v;T=obs(state)[3]
   tmp.append(abs(T))
   if a==.08:
    q=state[:Id.size];h=.0005
    fd=(turn(q,2*h)-8*turn(q,h)+8*turn(q,-h)-turn(q,-2*h))/(12*h)
    diff.append(abs(fd-T))
  tor.append(tmp)
 med=np.median(tor,axis=0)
 print(mode,med,'slopes',np.log2(med[:-1]/med[1:]),'max abs diff',max(diff))
 assert max(diff)<1.e-11
