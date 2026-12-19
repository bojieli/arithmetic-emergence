from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def nested(x,lag):
 best=None
 ix=np.arange(x.shape[1],dtype=np.int64)
 for ai,u in enumerate(x):
  for bi,v in enumerate(x):
   if ai==bi:continue
   lo=np.max([np.searchsorted(b,a) for a,b in zip(u.T,v.T)],axis=0)
   hi=np.min([np.searchsorted(b,a,'right')-1 for a,b in zip(u.T,v.T)],axis=0)
   n=m=1
   for step in range(100):
    f=n*ix-m*lo
    g=m*hi[lag:]-n*ix[lag:]+np.maximum.accumulate(f[:-lag])
    j=int(g.argmax())+lag
    if g[j-lag]<=0:break
    i=int(f[:j-lag+1].argmax())
    k,l=int(lo[i]),int(hi[j])
    n,m=l-k,j-i
    assert n>m>=lag and np.all(v[k]>=u[i]) and np.all(v[l]<=u[j])
    ppm=1e6*(n-m)/(n+m)
    if best is None or ppm>best['ppm']:
     best=dict(ppm=ppm,arms=[ai,bi],intervals=[i,j,k,l],start=(v[k]-u[i]).tolist(),end=(u[j]-v[l]).tolist(),phases=[z.tolist() for z in [u[i],u[j],v[k],v[l]]])
   else:raise AssertionError()
 return best
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 out=[]
 for site in ['core','sensor']:
  paths=[]
  for u in a.transpose(1,0,2):
   q=u[:,5:9:2]+1j*u[:,6:9:2]
   v=u[:,9:13:2]+1j*u[:,10:13:2]
   r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
   z=(q-1j*v/mass)[8:-8] if site=='core' else r[8:-8]-1j*velocity(r)/mass
   p=np.unwrap(np.angle(z),axis=0)
   paths.append((1200*(p-p[0])/[480.413,416.719])[29768:])
  valid=all(t['pre']<1e-8 and t['core'] and t['retention']>=.5 and t['charge']<.001 and t['energy']<=1e-5 and (site=='core' or t['far']) for t in rows)
  for avg in [False,True]:
   x=np.array(paths)
   x=np.lib.stride_tricks.sliding_window_view(x,49,axis=1).mean(-1) if avg else x[:,24:-24]
   assert x.shape==(5,8569,2) and np.diff(x,axis=1).min()>0
   for modes in [[0],[1],[0,1]]:
    for lag in [1200,2400]:
     out.append(dict(site=site,avg=avg,modes=modes,lag=lag,valid=valid,best=nested(x[:,:,modes],lag)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
