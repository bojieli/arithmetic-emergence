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
  rng=np.random.default_rng([source,seed,i//2 if source==1566 else 2,round(h*100),6250])
  perm=rng.permutation(125)
  X=a[:,i,13:].reshape(-1,3,125)[:,:,perm]
  X+=rng.uniform(-1e-5,1e-5,X.shape)
  est,_=extended(X,h)
  assert abs(est-row['lam'])<1e-8
  r=dict(seed=seed,h=h,eps=row['eps'],unequal=i%2,old=row['blind']['accepted'] and row['blind']['delayed']['passed'],accepted=False,exact=False,passed=False,joint=False)
  init,rank,condition=project(X,h)
  target=row.get('target',1.)
  r.update(source=source,target=target,first=False,retry=False,recovered=False)
  r.update(initial=init,rank=rank,condition=condition)
  for j,l in enumerate([] if init is None else [init]):
   g,b,v,ok,gap,_=solve(X,h,l)
   r.update(first=ok,minPre=float(b.min()),minPost=float(v.min()) if np.isfinite(v).all() else None,gap=gap)
   if not ok and gap>=.1 and np.array_equal(g,g.T):
    assert b.min()<=0 or v.min()<=0
    fitted,_=fit(X,h,g)
    retry=fitted['value']
    g2,b2,v2,passed,gap2,_=solve(X,h,retry)
    same=bool(np.array_equal(g2,g))
    ok=passed and same
    r.update(retry=True,recovered=ok,same=same,newgap=gap2,newPre=float(b2.min()),newPost=float(v2.min()) if np.isfinite(v2).all() else None)

   if not ok:continue
   result,u=fit(X,h,g)
   t=raw[:750].reshape(6,125)[i,perm]
   assert np.array_equal(t,row['truth'])
   exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   err=float(abs(np.sqrt(u/t)-1).max()) if u.min()>0 else None
   correct=bool((np.ptp(u)>.05)==(i%2))
   passed=bool(exact and correct and result['corr']>=.1 and err is not None and err<.01)
   r.update(accepted=True,exact=exact,stage=j,init=l,worst=err,correct=correct,passed=passed,joint=passed and abs(result['value']-target)<.01,**result)
   break
  out.append(r)
 return out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
