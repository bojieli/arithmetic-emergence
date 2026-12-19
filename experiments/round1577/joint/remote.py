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
  X+=rng.uniform(-1e-5,1e-5,X.shape)
  est,_=extended(X,h)
  assert abs(est-row['lam'])<1e-8
  r=dict(seed=seed,h=h,eps=row['eps'],unequal=i%2,old=row['blind']['accepted'] and row['blind']['delayed']['passed'],accepted=False,exact=False,passed=False,joint=False)
  for j,l in enumerate([est,.5,0.,1.]):
   g,_,_,ok,gap,_=solve(X,h,l)
   if j==0:assert ok==row['blind']['accepted']
   if not ok:continue
   result,u=fit(X,h,g)
   t=raw[:750].reshape(6,125)[i,perm]
   assert np.array_equal(t,row['truth'])
   exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   err=float(abs(np.sqrt(u/t)-1).max()) if u.min()>0 else None
   correct=bool((np.ptp(u)>.05)==(i%2))
   passed=bool(exact and correct and result['corr']>=.1 and err is not None and err<.01)
   r.update(accepted=True,exact=exact,stage=j,init=l,worst=err,correct=correct,passed=passed,joint=passed and abs(result['value']-1)<.01,**result)
   break
  out.append(r)
 return out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
