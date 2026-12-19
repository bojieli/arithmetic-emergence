from analyze import *
def fit(X,h,g):
 y0,x=readings(X,h,g,0.)
 yh,_=readings(X,h,g,.5)
 y1,_=readings(X,h,g,1.)
 quad=2*(y1+y0-2*yh)
 lin=y1-y0-quad
 z=(x[64:]+x[:-64])/2
 xx=x[32:-32]
 den=(xx*z).sum(0)
 def proj(y):
  v=y[32:-32]
  b=(v*z).sum(0)/den
  return b,(v-b*xx).ravel()
 (a,A),(b,B),(c,C)=map(proj,(y0,lin,quad))
 roots=[float(r.real) for r in np.roots([2*(C@C),3*(B@C),B@B+2*(A@C),A@B]) if abs(r.imag)<1e-8]
 def loss(t):
  e=A+t*(B+t*C)
  return float(e@e)
 t=min([0.,1.]+[v for v in roots if 0<v<1],key=loss)
 check=float(abs(y0+.37*(lin+.37*quad)-readings(X,h,g,.37)[0]).max())
 u,corr=instrument(*readings(X,h,g,t))
 error=float(abs(u-a-t*(b+t*c)).max())
 assert check<1e-11 and error<1e-9
 return dict(value=t,stationary=min(roots,key=lambda v:abs(v-t)) if roots else None,check=check,error=error,corr=corr),u
def project(X,h):
 x=X[:,1]
 c=x[8:-8];a=np.zeros_like(c)
 for k in range(1,9):
  a+=(-1)**(k+1)*2*comb(16,8+k)/(k*k*comb(16,8)*.25)*(x[8+k:len(x)-8+k]-c+(x[8-k:len(x)-8-k]-c))
 lap=((10+h)*(X[8:-8,2]-c)+(10-h)*(X[8:-8,0]-c))/(10*h*h)
 rho=c.mean(1,keepdims=True);y=c-rho
 kernel=(1-(np.arange(-6,7)/6)**2)**6
 kernel/=kernel.sum()
 def smooth(v):return np.lib.stride_tricks.sliding_window_view(v,13,axis=0)@kernel
 def weight(inv):return (c*inv).mean(1,keepdims=True)-y*inv
 t=.5
 for step in range(6):
  inv=1/(rho+t*y)
  w=weight(inv)
  target=smooth((a*w).sum(1))
  Z=smooth(lap*w)
  B,_,rank,spec=np.linalg.lstsq(Z,target,rcond=3e-6)
  if step==5:return float(t),int(rank),float(spec[-1]/spec[0])
  residual=target-Z@B
  jac=smooth(((a-lap*B)*weight(-y*inv**2)).sum(1))
  jac-=Z@np.linalg.lstsq(Z,jac,rcond=3e-6)[0]
  if jac@jac<1e-25:return None,int(rank),0.
  t=np.clip(t-(residual@jac)/(jac@jac),0.,1.)
def sample(name):
 data=json.loads(Path(name).read_text())
 raw=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r')
 assert hashlib.sha256(raw).hexdigest()==data['sha256']
 a=raw[750:].reshape(9601,6,388)
 out=[]
 for i,row in enumerate(data['rows']):
  seed,h=row['seed'],row['h']
  rng=np.random.default_rng([1566,seed,i//2,round(h*100),6250])
  perm=rng.permutation(125)
  X=a[:,i,13:].reshape(-1,3,125)[:,:,perm]
  clean,rank,condition=project(X,h)
  X+=rng.uniform(-1e-5,1e-5,X.shape)
  init,_,cond=project(X,h)
  r=dict(seed=seed,h=h,eps=row['eps'],unequal=i%2,clean=clean,cleanRank=rank,cleanCond=condition,initial=init,cond=cond,accepted=False,exact=False)
  if init is not None:
   import analyze
   g,_,_,ok,gap,_=solve(X,h,init)
   target=truth[np.ix_(perm,perm)]
   cand=np.zeros_like(g)
   np.put_along_axis(cand,analyze.ranking[:8],True,axis=0)
   r.update(accepted=ok,exact=bool(np.array_equal(g,target)),missing=int((target&~g).sum()),excluded=int((target&~cand).sum()),nonreciprocal=int((g&~g.T).sum()),margin=gap)
  out.append(r)
 return out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
