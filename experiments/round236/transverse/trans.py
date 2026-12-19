import numpy as np
from dual_rank import system,json,Path
A=np.array([.08804304120602668,-.08773406624564173,-.08773406624564173,.08804304120602668])
E=np.array([1,(1+.04*A[0])**2,(1+.04*A[0])**2,1])
K0=.20890894205034952
C=12*(1+K0)
sigma=np.sqrt(8/5)*1.e-8
xy=[(a,b) for a in range(3) for b in range(a+1)]
def modes(d):
 n,T=520*d,20*d
 return [(a,b,m,i) for i in [0,1] for a,b in xy for m in range(T-2)]
def basis(d):
 n,T=520*d,20*d
 K=K0/d**2;H=1+K0-K
 U=np.array(modes(d))
 a,b,m,v=U.T
 kw=2*np.pi*m/n
 lw=K*(2-2*np.cos(kw))+H*(2-2*np.cos(5*kw))
 l=lw+K*(4-2*np.cos(2*np.pi*a/5)-2*np.cos(2*np.pi*b/5))
 x=1.-v;y=x-v/T;P=[]
 for t in range(T):
  P.append(.032*(1-l/C)*x)
  x,y=2*x-y+.04*(A[t%4]-l)*x,x
 P=np.array(P)
 g=np.average(P,axis=0,weights=np.tile(E,5*d))*(a+b==0)
 X,Y=np.mgrid[:5,:5]
 M=np.cos(2*np.pi*(X.reshape(-1,1)*a+Y.reshape(-1,1)*b)/5)
 signals=[]
 for r in (1,2):
  lap=np.zeros((25,25),complex)
  # B(g)q rows, written with one coefficient per oriented transverse edge
  edge=[]
  for i in range(25):
   x,y=divmod(i,5)
   for u,v in [(1,0),(-1,0),(0,1),(0,-1)]:
    j=(x+u)%5*5+(y+v)%5
    phase=np.exp(2j*np.pi*r*x*v/5)
    lap[i,i]+=K
    lap[i,j]-=K*phase
    edge.append((i,j,phase))
  values,V=np.linalg.eigh(lap)
  q=z=np.eye(25,dtype=complex)[:,0]
  h=p=np.zeros((25,len(U)),complex)
  stream=[]
  for t in range(T):
   f=np.zeros_like(h)
   for i,j,phase in edge:f[i]+=K*(M[i]+M[j])*(q[i]-phase*q[j])
   h,p=2*h-p+.04*((A[t%4]-values[:,None]-lw)*h+P[t]*(V.conj().T@f)),h
   q,z=2*q-z+.04*(A[t%4]*q-lap@q),q
   stream.append((V[0,:]@h).real)
  signals.append(np.array(stream))
 first,second=signals
 J=np.vstack([first+second,(first-second)[3:]])
 axial=np.array(system(d))
 ncol=n//2+1
 j=list(range(T-2))+list(range(ncol,ncol+T-2))
 error=float(np.max(np.abs(np.vstack((J,g))[:,a+b==0]-axial[:,j])))
 assert error<1.e-12
 return J,g,error
def apply(d,coef):
 n,T=520*d,20*d
 K=K0/d**2;H=1+K0-K
 coef=np.array(coef).reshape(-1,len(xy),T-2)
 i,j=np.mgrid[:5,:5]
 B=np.array([np.cos(2*np.pi*(i*a+j*b)/5) for a,b in xy])
 M=np.cos(2*np.pi*np.outer(np.arange(T-2),np.arange(n))/n)
 x=np.einsum('axy,am,mw->xyw',B,coef[0],M,optimize=True)
 old=x-np.einsum('axy,am,mw->xyw',B,coef[1],M,optimize=True)/T if len(coef)>1 else x
 q=np.zeros((2,5,5,n),complex);q[:,0,0,:]=1
 prev=q
 Y=np.exp(2j*np.pi*np.arange(1,3)[:,None,None,None]*i[None,:,:,None]/5)
 def lap(v):
  return sum(K*(2*v-np.roll(v,1,k)-np.roll(v,-1,k)) for k in (0,1,2))+H*(2*v-np.roll(v,5,2)-np.roll(v,-5,2))
 def filt(v):return v-lap(v)/C
 stream=[];avg=[];local=[]
 for t in range(T):
  S=filt(x)
  inv=1/np.sqrt(1+S*S)
  b=S*inv
  avg.append(.032*np.mean(b[:,:,0]));local.append(.032*b[0,0,0])
  F=H*(np.roll(q,-5,3)+np.roll(q,5,3)-2*q)
  G=np.zeros_like(x)
  for k in (0,1,2):
   for step in (1,-1,4,-4):
    phase=Y if step in (1,-4) else Y.conj()
    phase=phase if k==1 else 1.
    w=K*(.8 if abs(step)==1 else .2)
    L=.032*w*(b+np.roll(b,-step,k))
    diff=q-phase*np.roll(q,-step,k+1)
    F+=(L-(K if abs(step)==1 else 0.))*diff
    ds=S-np.roll(S,-step,k)
    G+=L*ds+.016*inv**3*w*ds**2
  x,old=2*x-old+.04*(A[t%4]*x-lap(x)+filt(G-S**5/d**4)),x
  q,prev=2*q-prev+.04*(A[t%4]*q+F),q
  stream.append(q[:,0,0,0].real)
 first,second=np.array(stream).T
 return np.r_[first+second,(first-second)[3:]],np.average(avg,weights=np.tile(E,5*d)),np.average(local,weights=np.tile(E,5*d)),np.array(stream)
def run(d):
 J,g,error=basis(d)
 rng=np.random.default_rng(236+d)
 x=rng.normal(size=g.shape);x*=1.e-4/np.linalg.norm(x,1)
 y,p,_,_=apply(d,x)
 z,h,_,_=apply(d,-x)
 diff=np.linalg.norm(y-z-2*J@x)
 print('check',d,error,diff,p-h-2*g@x,flush=True)
 assert diff<1.e-10 and abs(p-h-2*g@x)<1.e-10
 frozen=json.loads(Path('frozen.json').read_text())[str(d)]['drift_pair']['weights']
 out=dict(axial=error,check=diff,checkP=float(p-h-2*g@x))
 for name,count in [('rest',len(g)//2),('moving',len(g))]:
  B=J[:,:count];G=g[:count]
  r=np.linalg.svd(B,full_matrices=False)
  reg=sigma/.006
  new=r.U@((r.S/(r.S**2+reg**2))*(r.Vh@G))
  def bound(w):return float(sigma*np.linalg.norm(w)+.006*np.max(np.abs(G-np.asarray(w)@B)))
  keep=r.Vh[r.S>r.S[0]*1.e-10,:]
  v=G-keep.T@(keep@G)
  assert np.linalg.norm(v)>1.e-12
  v*=min(.003/np.linalg.norm(v,1),.25*sigma/np.linalg.norm(B@v))*(1-1.e-12)
  y,p,l,u=apply(d,v);z,h,o,w=apply(d,-v)
  x=dict(frozen=bound(frozen),fit=bound(new),coeff=v.tolist(),P=float(p-h),point=float(l-o),predicted=float(2*G@v),
    distance=float(np.linalg.norm(y-z)/sigma),linear=float(np.linalg.norm(2*B@v)/sigma),positive=u.tolist(),negative=w.tolist())
  print(d,name,x['frozen'],x['fit'],x['P'],x['point'],x['distance'],x['linear'],flush=True)
  out[name]=x
 return out
if __name__=='__main__':
 Path('results.json').write_text(json.dumps({d:run(d) for d in (1,2,3)},indent=1))
