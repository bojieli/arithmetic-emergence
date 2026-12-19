from evolve import *
def expand(args):
 name,l,ratio=args;dt=.05;N=165;p=2*np.pi*4/N
 f=np.array(list(map(int,name)));x,y,z=np.indices((N,5,5)).reshape(3,-1)
 def I(a,b,c):return ((a%N)*5+b%5)*5+c%5
 nbr=[I(x+h,y,z) for h in [1,-1,3,-3]]+[I(x,y+h,z+h*f[x%5]) for h in [1,-1]]
 # Operate on axis-major copies to evolve exact and variational dynamics together.
 def M(q):return (4*q-.5*sum(q[j] for j in nbr[:4])-sum(q[j] for j in nbr[4:]))/8
 def T(q):return 2*q-np.roll(q,125,axis=0)-np.roll(q,-125,axis=0)
 def mode(px,k,r,b):
  w,v,e=band(f,px,k,r)
  return w[b],v[x%5,b]*np.exp(1j*(px*x+2*np.pi*(k*y+r*z)/5))
 a,u=mode(p,0,1,0);b,v=mode(-p,l,1,0);d,w=mode(0,l,2,4)
 v*=ratio*np.exp(.37j);norm=np.vdot(w,w).real
 freq=lambda x:2*np.arcsin(.5*dt*x)/dt
 amps=np.array([.001,.0005,.00025])
 init=np.r_[1,0,0,0,1,0,0,0,amps]
 q=2*(u+v).real[:,None]*init
 vel=2*(u*np.sin(dt*freq(a))+v*np.sin(dt*freq(b))).imag[:,None]*init/dt
 data=[]
 for i in range(3201):
  if i%20==0:data.append(np.sum(w.conj()[:,None]*q,axis=0)/norm)
  F=q+.5*q*q
  for j in [0,4]:
   Q=q[:,j:j+4]
   for h in range(4):
    F[:,h+j]=Q[:,h]+.5*sum(Q[:,t]*Q[:,h-1-t] for t in range(h))
  m=M(F);h5=T(q)
  F=(1+q)*m
  for j in [0,4]:
   for h in range(4):
    F[:,h+j]=m[:,h+j]+sum(q[:,j+t]*m[:,j+h-1-t] for t in range(h))
  vel-=dt*(.5 if i==0 else 1)*(F+h5/25+T(h5)/300)
  vel[:,5]-=vel[:,5].mean()
  q+=dt*vel
 data=np.array(data)[80:]/160
 rms=lambda a:np.sqrt(np.mean(abs(a)**2))
 results=[]
 for idx,A in enumerate(amps):
  truth=data[:,8+idx]/A**2
  second=data[:,1];fourth=second+A*A*data[:,3];filtered=data[:,5]+A*A*data[:,7]
  results.append([name,l,ratio,A,rms(truth),rms(second),rms(truth-second),rms(truth-fourth),rms(truth-filtered),rms(data[:,3]),rms(data[:,7])])
 return results
if __name__=='__main__':
 jobs=[('01324',1,1),('01243',2,1),('01324',2,1),('01243',1,1)]+[('01234',1,r) for r in [1,.5,1.5]]
 with ProcessPoolExecutor(7) as pool:
  for lines in pool.map(expand,jobs):
   for line in lines:print(*line,flush=True)
