from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def bound(x,lag,avg):
 from numpy.lib.stride_tricks import sliding_window_view
 m=sliding_window_view(x,49,axis=1).mean(-1) if avg else x[:,24:-24]
 assert np.diff(m,axis=1).min()>0
 matched=(-1e9,);nested=(-1e9,);smooth=(-1e9,)
 for a,u in enumerate(m):
  for b,v in enumerate(m):
   if a==b:continue
   lo=np.searchsorted(v,u[:-lag])
   hi=np.searchsorted(v,u[lag:],'right')-1
   i=int((hi-lo).argmax())
   j,k=int(lo[i]),int(hi[i])
   n=k-j
   if n>=lag:
    assert v[j]>=u[i] and v[k]<=u[i+lag]
    nested=max(nested,(1e6*(n-lag)/(n+lag),a,b,i,j,k,float(v[j]-u[i]),float(u[i+lag]-v[k])))
   ix=np.searchsorted(v,u).clip(1,len(v)-1)
   ix-=abs(v[ix-1]-u)<abs(v[ix]-u)
   for length in (lag,lag+8,lag+16):
    I=np.arange(len(u)-length)
    J=I+length
    K,L=ix[I],ix[J]
    mask=L-K>=lag
    p=u[I]-v[K];q=u[J]-v[L]
    y=(q-p-.5*(length-L+K)-.02*(abs(p)+abs(q)))*2e6/(length+L-K)
    if mask.any():
     j=int(np.where(mask,y,-np.inf).argmax())
     matched=max(matched,(float(y[j]),a,b,int(I[j]),int(J[j]),int(K[j]),int(L[j]),float(p[j]),float(q[j])))
   gap=u-v
   g=sliding_window_view(abs(x[a]-x[b]),49).mean(-1) if avg else abs(gap)
   y=(gap[lag:]-gap[:-lag]-.02*(g[lag:]+g[:-lag]))*1e6/lag
   l=int(y.argmax())
   smooth=max(smooth,(float(y[l]),a,b,l,float(gap[l]),float(gap[l+lag]),float(g[l]),float(g[l+lag])))
 return dict(matched=matched,nested=nested,smooth=smooth)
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
  for mode,x in enumerate(np.array(paths).transpose(2,0,1)):
   for lag in (1200,2400):
    for avg in (False,True):out.append(dict(site=site,mode=mode,lag=lag,avg=avg,valid=valid,**bound(x,lag,avg)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
