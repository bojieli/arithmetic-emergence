from core import *
def setup(d):
 K=K0/d**2
 wave=[];prev=[];angle=[]
 for r in (1,2):
  b=np.arange(5)
  L=K*(np.diag(4-2*np.cos(2*np.pi*r*b/5))-np.roll(np.eye(5),1,0)-np.roll(np.eye(5),-1,0))
  w,U=np.linalg.eigh(L)
  a=np.eye(2)
  for s in A:a=np.array([[2+.04*(s-w[0]),-1],[1,0]])@a
  th=np.arccos(np.trace(a)*.5)
  l=(np.exp(-1j*th)-a[0,0])/a[0,1]
  prev.append(l);angle.append(th)
  wave.append([U[(b+j)%5,0,None]*np.exp(2j*np.pi*r*j*b[None,:]/5)/np.sqrt(5) for j in range(5)])
 return np.array(wave),np.array(prev),np.array(angle)
def phase(u,p,prev,theta,d):
 l=prev.conj()[:,None]
 z=(p-l*u)/(prev[:,None]-l)
 return -np.angle(z*np.exp(5j*d*theta[:,None]))/(5*d*theta[:,None])
def run(d,v=None,mode=None):
 n,T=520*d,20*d
 K=K0/d**2;H=1+K0-K
 X,Y=np.mgrid[:5,:5]
 if mode is not None:
  n=5;x=np.full((5,5,n),mode);old=x.copy()
 else:
  a=np.asarray(v).reshape(-1,len(xy),T-2)
  B=np.array([np.cos(2*np.pi*i*X/5)*np.cos(2*np.pi*j*Y/5) for i,j in xy])
  W=np.cos(2*np.pi/n*np.outer(np.arange(T-2),np.arange(n)))
  x=np.einsum('axy,am,mw->xyw',B,a[0],W,optimize=True)
  old=x-np.einsum('axy,am,mw->xyw',B,a[1],W,optimize=True)/T if len(a)>1 else x
 psi,l,th=setup(d)
 q=np.repeat(psi[...,None],n,axis=-1)
 prior=l[:,None,None,None,None]*q
 rotation=np.exp(2j*np.pi*np.arange(1,3)[:,None,None,None,None]*X[None,None,:,:,None]/5)
 def lap(u):return sum(K*(2*u-np.roll(u,1,k)-np.roll(u,-1,k)) for k in (0,1,2))+H*(2*u-np.roll(u,5,2)-np.roll(u,-5,2))
 def filt(u):return u-lap(u)/C
 obs=[]
 for t in range(T):
  S=filt(x)
  inv=1/np.sqrt(1+S*S)
  b=S*inv
  obs.append(.032*np.mean(b[:,:,0]))
  F=H*(np.roll(q,-5,4)+np.roll(q,5,4)-2*q)
  G=np.zeros_like(x)
  for k in range(3):
   for step in ((-1,1) if k<2 else (-1,1,-4,4)):
    # ±4 and ∓1 coincide on each transverse five-site line.
    w=K if k<2 else K*(.8 if abs(step)==1 else .2)
    factor=(rotation if step==1 else rotation.conj()) if k==1 else 1
    L=.032*w*(b+np.roll(b,-step,k))
    F+=(L-(K if abs(step)==1 else 0))*(q-factor*np.roll(q,-step,k+2))
    ds=S-np.roll(S,-step,k)
    G+=L*ds+.016*inv**3*w*ds**2
  x,old=2*x-old+.04*(A[t%4]*x-lap(x)+filt(G-S**5/d**4)),x
  q,prior=2*q-prior+.04*(A[t%4]*q+F),q
 def cell(u):return np.sum(u[...,0]*psi.conj(),axis=(2,3))
 def point(u):return u[:,:,0,0,0]/psi[:,:,0,0]
 z=phase(cell(q),cell(prior),l,th,d)
 w=phase(point(q),point(prior),l,th,d)
 return dict(mean=float(np.average(obs,weights=np.tile(E,5*d))),phase=z.tolist(),point=w.tolist())
def scalar(d,bias):
 q=[]
 for r in (1,2):
  v=np.ones(5)
  for i in range(400):
   u=np.roll(v,1)+np.roll(v,-1)+(4+2*np.cos(2*np.pi*r*np.arange(5)/5))*v
   v=u/u[0]
  m=K0*(8-u[0])/d**2
  a,b,c,e=1.,0.,0.,1.
  for g in A:
   f=2+.04*(g-m)
   a,b,c,e=f*a-c,f*b-e,a,b
  th=np.arccos((a+e)/2);l=(np.exp(-1j*th)-a)/b
  x=y=bias
  w,z=1.,l
  for t in range(20*d):
   p=.032*x/np.sqrt(1+x*x)
   w,z=2*w-z+.04*(A[t%4]-m*(1-2*p))*w,w
   x,y=2*x-y+.04*(A[t%4]*x-x**5/d**4),x
  h=(z-l.conjugate()*w)/(l-l.conjugate())
  q.append(-np.angle(h*np.exp(5j*d*th))/(5*d*th))
 return np.array(q)
def study(d,samples):
 checks={}
 for bias in (0.,.002,-.002):
  out=run(d,mode=bias)
  pred=scalar(d,bias)
  err=max(float(np.max(abs(np.array(out[tag])-pred[:,None]))) for tag in ('phase','point'))
  assert err<1.e-10
  checks[bias]=err
 data={'checks':checks}
 for label,rows in samples.items():
  row=rows[-1]
  v=np.array(row['coeff'])
  a=run(d,v);b=run(d,-v)
  P=a['mean']-b['mean']
  assert abs(P-row['patch'])<1.e-14
  op=dict(positive=a,negative=b,target=P)
  for tag in ('phase','point'):
   z=np.array(a[tag])-np.array(b[tag])
   m=z.mean(axis=1)
   op[tag]=dict(values=z.tolist(),average=m.tolist(),ratio=(-m/P).tolist(),minimum=z.min(axis=1).tolist(),maximum=z.max(axis=1).tolist())
   print(d,label,tag,P,m,-m/P,flush=True)
  data[label]=op
 return data
if __name__=='__main__':
 launches=json.loads(Path('launches.json').read_text())
 Path('results.json').write_text(json.dumps({d:study(int(d),r) for d,r in launches.items()},indent=1))
