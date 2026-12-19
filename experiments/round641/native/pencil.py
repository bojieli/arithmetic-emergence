from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round594/static')
from stationary import *
from scipy.interpolate import CubicSpline
from scipy.optimize import newton
from scipy.sparse.linalg import splu
s=Path('../../round571/sensitivity/discrete.py').read_text().split('def setup')[1].split('if __name__')[0]
s=s.replace("data=np.load(glob.glob('../../round494/moving/rawm0.407*.npz')[0])","data=np.load(sorted(glob.glob('../../round494/moving/rawm*.npz'))[family])").replace("r,w=data['r'][:round(R/h)],float(data['w']);X=data['A'][:len(r),:9]","r,w=np.arange(h/2,R,h),float(data['w']);X=CubicSpline(np.r_[-data['r'][:3][::-1],data['r']],np.concatenate([data['A'][:3][::-1],data['A']]))(r)")
exec('def setup'+s)
replace(0)
def mat(j):
 x,y=np.indices((5,5)).reshape(2,-1)
 M=4*np.eye(25,dtype=complex)
 for s in [-1,1]:
  M[idx,5*((x+s)%5)+y]-=1
  M[idx,5*x+(y+s)%5]-=np.exp(4j*np.pi*j*x*s/5)
 return M/8
def solve_case(job):
 global family
 family,dt,h,R,odd=job
 label=['mixed','pure','weak'][family]
 U,w,_,_,_,_,r=setup(dt,h=h,R=R)
 X=U/r[:,None,None];X[:,0]+=1
 A={j:v[:,lookup] for j,v in mix.unpack(X).items()}
 N=4;L=len(r)
 C=np.eye(25)[:,sub];C=C+(-1 if odd else 1)*C[inv]
 if odd:C=C[:,1:]
 C/=np.linalg.norm(C,axis=0)
 k=C.shape[1];jj=np.arange(-N,N+1);d=len(jj)*k;D=d*L
 H=np.zeros((L,d,d),complex)
 sl=lambda i:slice(k*(i+N),k*(i+N+1))
 reps=sub[1:] if odd else sub
 V={j:A[j][:,reps] for j in jj}
 B={j:C.T@mat(j)@C for j in range(-2*N,2*N+1)}
 for i in jj:
  for j in jj:
   g=sum(A[t]*A[i-j-t] for t in A if i-j-t in A)@mat(i-j).T/2
   block=g[:,reps,None]*np.eye(k)
   for t in A:
    if i-j-t in A:block+=V[i-j-t][:,:,None]*B[j+t]*V[t][:,None,:]
   H[:,sl(i),sl(j)]=block
 print(job,'w',w,'herm',np.max(abs(H-H.conj().transpose(0,2,1))),flush=True)
 T=sp.diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
 T[0,0]+=1/h**2
 G=(sp.kron(T+h*h/12*(T@T),sp.eye(d))+sp.bsr_matrix((H,np.arange(L),np.arange(L+1)),shape=(D,D))).tocsc()
 del H
 mass=[np.linalg.eigh(B[j]) for j in jj]
 def matrix(z):
  f=w*jj+1j*z
  b=(2*np.sin(f*dt/2)/dt)**2
  diag=np.tile(np.repeat(-b,k),L)
  bd=np.zeros((d*2,d*2),complex)
  for j,x,(m,v) in zip(jj,b,mass):
   a=x-m*A[0][-1].mean()**2
   a=2*a/(1+np.sqrt(1+h*h*a/3))
   p=np.where(a.real>0,np.sign((w*j+1j*z).real)*np.sqrt(a),1j*np.sqrt(-a))
   g=(v*np.exp(2j*np.arcsin(h*p/2)))@v.conj().T/h**2
   l=sl(j);l2=slice(l.start+d,l.stop+d)
   bd[l2,l2]=-g-h*h/12*(4/h**2*g-g@g)
   bd[l,l2]=bd[l2,l]=g/12
  i,j=bd.nonzero()
  return G+sp.diags(diag)+sp.coo_matrix((bd[i,j],(i+D-2*d,j+D-2*d)),shape=(D,D))
 def fun(z,save=False):
  J=matrix(z)
  lu=splu(J.tocsc(),permc_spec='NATURAL')
  x=lu.solve(u)
  if save:
   y=lu.solve(u.conj(),trans='T')
   return x.reshape(L,len(jj),k),y.reshape(L,len(jj),k)
  return 1/(u.conj()@x)
 g=np.random.default_rng(620).normal(size=(2,25,5))*np.array([1,.4])[:,None,None]
 P=np.exp(4j*np.pi*jj[:,None]*np.arange(5)/5)
 d0=np.load('../../round494/moving/'+label+'.npz')
 x0=np.zeros((2,L,25,5))
 for j in jj:
  v0=mix.unpack(d0['A'][np.round(r*50).astype(int)])[j][:,lookup]
  v1=A[j]-(1 if j==0 else 0.)
  x0[0]+=((v0-v1)[:,:,None]*P[j+N]).real
  x0[1]+=((-1j*(j*float(d0['w'])*v0-np.sin(w*j*dt)/dt*v1))[:,:,None]*P[j+N]).real
 seed=g[:,None]*np.exp(-r*r/288)[None,:,None,None]
 intro=[(1,.78765),(1,.78872),(2,.44869)] if not odd else [(1,0.)]
 if family==2:intro=[(1,.81375),(1,.81392),(2,.466)] if not odd else []
 for mode,om in intro:
  u=np.zeros((L,len(jj),k),complex)
  u[:,mode+N]=r[:,None]*np.linalg.norm(A[1],axis=1)[:,None]*np.random.default_rng(621).normal(size=k)
  if mode==1 and not odd:u[:,mode+N]=r[:,None]*(A[1].conj()@C)
  if mode==2 and not odd:u[:,mode+N]=r[:,None]*np.linalg.norm(A[1],axis=1)[:,None]*(np.ones(25)@C)
  u=u.ravel()/np.linalg.norm(u)
  try:
   z0=1j*om+(2.4e-5 if odd else 5e-6)
   z=newton(fun,z0,x1=z0+1e-6,tol=2e-12,maxiter=18)
   xx,yy=fun(z,True)
  except Exception as exc:print('failed',job,om,exc,flush=True);continue
  xx=xx@C.T; yy=yy@C.T
  x=xx[0,mode+N]/r[0];xx/=np.linalg.norm(x)
  dd=np.sinh((z-1j*jj*w)*dt)/dt
  den=2*np.sum(xx*yy*dd[None,:,None])
  coeff=[]
  for e in [0,1e-7,1e-5]:
   dx,dp=((x0+e*seed)*r[None,:,None,None]@P.conj().T/5).transpose(0,1,3,2)
   c=np.sum(yy*(dp+dd[None,:,None]*dx))/den
   coeff.append(c)
  i=np.argmin(abs(r-100))
  grad=(8*(xx[i+1]-xx[i-1])-(xx[i+2]-xx[i-2]))/(12*h)
  power=8*np.pi/25*np.sum(np.imag(xx[i].conj()*grad)*(-dd.imag[:,None]),axis=1)
  name=f'{label}_{h}_{dt}_{odd}_{om}'
  print('pole',name,w,z,'coeff',abs(np.array(coeff)),'power',power.sum(),'parts',power.round(6),flush=True)
  np.savez_compressed(name,w=w,z=z,coeff=coeff,power=power,mode=mode,x=xx[0]/r[0],r=r,A=A[1][:3],A2=A[2][:3])
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(0,dt,h,150,o) for h,dt in [(1,.05),(1,.1),(.5,.05)] for o in [0,1]]))
