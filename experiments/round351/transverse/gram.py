from calc import *
from scipy.special import j1
from scipy.fft import dct
from numpy.polynomial.chebyshev import chebint,chebvander,chebval
from numpy.polynomial.legendre import leggauss
from functools import lru_cache
c=math.sqrt(alpha*(1+K0));mu=alpha*K0
eps=2e-6
@lru_cache(None)
def spec(tag,j):
 l,p=eig(tag,np.array([0]),np.array([0]),1,1)
 return mu*l.reshape(5,5,5)[:,j].ravel(),5*p.reshape(5,5,5)[:,j].ravel()
def grid(times,order):
 cuts=np.unique(np.r_[0.,44.,*[np.abs(w+h*c*times) for w in (0.,8.) for h in (-1,1)]])
 a,b=cuts[:-1],cuts[1:]
 z,w=leggauss(order)
 return ((a+b)[:,None]/2+(b-a)[:,None]*z/2).ravel(),((b-a)[:,None]*w/2).ravel()
def operators(ts,order,degree,rules):
 # Positive-time coordinate z=s/t. Kernel on 0≤z≤1 has density −a t² J1(x)/(2x), x²=a t²(1−z²).
 # For the symmetric measure, P(s≥z)=Y(t,0)/2 + integral of this density from z to 0.
 x,h=grid(ts,order)
 N=len(rules);M=degree
 out=np.zeros((N,2,2,len(ts),len(x)+1))
 nodes=np.cos(np.arange(M+1)*np.pi/M)
 lam=np.stack([spec(tag,j)[0] for tag in rules for j in (1,2)])
 p=np.stack([spec(tag,j)[1] for tag in rules for j in (1,2)])
 err=0.
 for i,t in enumerate(ts):
  a=lam*t*t
  b=np.sum(p*np.cos(np.sqrt(a)),axis=1)
  arg=np.sqrt(a[:,:,None]*(1-nodes**2))
  v=np.sum((a*p)[:,:,None]*np.divide(j1(arg),arg,out=np.full_like(arg,.5),where=arg!=0),axis=1)*.5
  u=dct(v,type=1,axis=1)/M;u[:,[0,-1]]*=.5
  C=chebint(u,axis=1)
  C[:,0]+=b*.5-chebval(0.,C.T)
  err=max(err,float(np.max(abs(np.sum(C,axis=1)-.5))))
  for o,w in enumerate((0.,8.)):
   def tail(s):
    if t==0:return (s[None,:]<0)*b[:,None]
    z=s/(c*t)
    mat=C@chebvander(np.clip(z,-1,1),M+1).T
    mat[:,z>1]=0.
    mat[:,z< -1]=b[:,None]
    return mat
   A=tail(x-w)+tail(x+w)
   out[:,:,o,i,0]=b.reshape(N,2)
   out[:,:,o,i,1:]=A.reshape(N,2,-1)
 print('jump error',err,'points',len(x),flush=True)
 assert err<1e-9
 return out,x,h
def radius(w,b,A,B,same):
 w=w/sum(abs(w))
 numerator=float(w@b-eps)
 den=float(np.linalg.norm(w@(A-B))) if same else float(np.linalg.norm(w@A)+np.linalg.norm(w@B))
 return numerator/den
def run(A,B,h,same):
 b=A[:,0]-B[:,0];A=A[:,1:]*np.sqrt(h);B=B[:,1:]*np.sqrt(h)
 H=A-B if same else np.c_[A,B]
 G=H@H.T
 lam,Q=np.linalg.eigh(G);R=Q.T@b
 W=Q@(R[:,None]/(np.maximum(lam,0)[:,None]+np.logspace(-14,0,57)))
 W/=np.sum(abs(W),axis=0)
 den=np.linalg.norm(W.T@(A-B),axis=1) if same else np.linalg.norm(W.T@A,axis=1)+np.linalg.norm(W.T@B,axis=1)
 score=(W.T@b-eps)/den
 i=np.argmax(score)
 w=W[:,i]
 return dict(radius=radius(w,b,A,B,same),w=w.tolist())
if __name__=='__main__':
 ts=np.arange(65)/2
 X,x,h=operators(ts,6,96,tags)
 A=X[tags.index('01234')].reshape(-1,len(x)+1)
 D={}
 for i,tag in enumerate(tags):
  if tag=='01234':continue
  for sw in (0,1):
   B=X[i,::(-1 if sw else 1)].reshape(-1,len(x)+1)
   for same in (0,1):D[f'{same}/{tag}/{sw}']=run(A,B,h,same)
  if i%10==0:print(i,tag,flush=True)
 for s in '01':print(s,sorted((v['radius'],k) for k,v in D.items() if k[0]==s)[:4],flush=True)
 Path('gram.json').write_text(json.dumps(D))
