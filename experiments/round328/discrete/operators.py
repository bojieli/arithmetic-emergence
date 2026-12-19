from calc import *
from scipy.linalg import svd
def temporal(i):return np.where(np.isin(np.asarray(i)%4,[1,2]),b,a)
def spectrum(tag,d,j):
 v,w=eig(tag,np.array([0]),np.array([0]),1,1)
 x=.04*K0/d**2*v.reshape(5,5,5)[:,j].ravel()
 z=w.reshape(5,5,5)[:,j].ravel()*5
 return x,z
def targets(d):
 ab=[];weights=[]
 for j in range(3):
  x,w=spectrum(r['ref'],d,j);ab.extend(x)
  z=np.zeros((3,len(x)));z[j]=w;weights.append(z)
 u,idx=np.unique(np.round(ab,15),return_inverse=True)
 q=np.asarray([np.bincount(idx,weights=w) for w in np.concatenate(weights,axis=1)])
 return u,q
def basis(x,n):
 u=np.ones((n+1,len(x)));u[1]=a-x-1
 gain=temporal(np.arange(n))
 for i in range(1,n):u[i+1]=(gain[i]-x)*u[i]-u[i-1]
 return u
def response(x,n):
 assert n%4==0
 h=a-x;g=b-x
 q=h-1;v=g*q-1;y=g*v-q;z=h*y-v
 th=np.arccos(np.minimum(1,(y+z)/2))
 return np.cos((n//4)*th)+.5*(z-y)*np.where(th>0,np.sin((n//4)*th)/np.where(th>0,np.sin(th),1),n//4)
def exact(d):
 x,q=targets(d)
 N=160*d
 t=temporal(np.arange(N+1))
 cur=np.zeros((len(x),N+1));cur[:,0]=1
 prev=cur.copy()
 out=[]
 for i in range(N):
  nxt=(t[i]-t[:i+2]-x[:,None])*cur[:,:i+2]-prev[:,:i+2]
  nxt[:,:-1]+=cur[:,1:i+2]
  nxt[:,1:]+=cur[:,:i+1]
  nxt[:,0]+=cur[:,0]
  prev[:,:i+2]=nxt
  cur,prev=prev,cur
  if (i+1)%(20*d)==0:out.append(q@cur)
 return np.array(out)
def fit(d):
 x,q=targets(d)
 raw=exact(d)
 result=np.zeros_like(raw)
 stats=[]
 cap=.04*(4*(1+K0)+8*K0/d**2)
 for i,n in enumerate(np.arange(20*d,160*d+1,20*d)):
  nodes=cap*.5*(1+np.cos((np.arange(n+1)+.5)*np.pi/(n+1)))
  U,S,Vh=svd(basis(nodes,n),full_matrices=False,check_finite=False)
  keep=S>S[0]*1.e-11
  y=q@response(nodes[None,:]+x[:,None],n)
  C=((y@Vh[keep].T)/S[keep])@U[:,keep].T
  result[i,:,:n+1]=C
  test=cap*.5*(1+np.cos(np.arange(4*n+5)*np.pi/(4*n+4)))
  u=basis(test,n)
  z=q@response(test[None,:]+x[:,None],n)
  arow=raw[i,:,:n+1]
  item=dict(rank=int(keep.sum()),exact_norm=float(np.max(abs(arow).sum(axis=1))),band_norm=float(np.max(abs(C).sum(axis=1))),exact_error=float(np.max(abs(arow@u-z))),band_error=float(np.max(abs(C@u-z))))
  stats.append(item)
 print(d,'last',stats[-1],'max regular error',max(g['band_error'] for g in stats),flush=True)
 return dict(stats=stats,raw=raw.tolist(),band=result.tolist())
if __name__=='__main__':
 out={d:fit(d) for d in (1,2,4,8)}
 Path('operators.json').write_text(json.dumps(out))
