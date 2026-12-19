import numpy as np
def search(A,B,lag=2400):
 assert min(np.diff(A).min(),np.diff(B).min())>0
 l=np.searchsorted(B,A-1e-8,side='right')-1
 r=np.searchsorted(B,A+1e-8)
 k=np.arange(len(A))
 last=np.minimum(k-lag,np.searchsorted(l,r-lag,side='right')-1)
 ok=(r<len(B))&(last>=np.searchsorted(l,0))
 if len(B)<=lag:return None
 cost=1999*k-2001*l
 cost[l<0]=10**15
 w=1999*k-2001*r-np.minimum.accumulate(cost)[last.clip(0)]
 w[~ok]=-10**15
 first=np.maximum(np.searchsorted(l,0),np.searchsorted(l,r-lag,side='right'))
 short=1999*(k-first)-2001*lag
 short[(first>k-lag)|(r>=len(B))]=-10**15
 if max(w.max(),short.max())==-10**15:return None
 if short.max()>w.max():
  j=int(short.argmax());i=int(first[j])
  u=int(min(l[i],len(B)-1-lag));v=u+lag
  w[j]=short[j]
 else:
  j=int(w.argmax());i=int(cost[:last[j]+1].argmin())
  u=int(l[i]);v=int(r[j])
 a=j-i;b=v-u
 assert min(a,b)>=lag and w[j]==1999*a-2001*b
 assert B[u]<A[i]<A[j]<B[v]
 return dict(ticks=[i,j,u,v],phases=[A[i],A[j],B[u],B[v]],excess=int(w[j]),ppm=1e6*(a-b)/(a+b))
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 data=json.loads(Path(name).read_text());out=[]
 for site in ('core','sensor'):
  phases=[];valid=[]
  for i,row in enumerate(data['rows']):
   u=a[:,i]
   q=u[:,5:9:2]+1j*u[:,6:9:2]
   v=u[:,9:13:2]+1j*u[:,10:13:2]
   r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
   z=(q-1j*v/mass)[8:-8] if site=='core' else r[8:-8]-1j*velocity(r)/mass
   p=np.unwrap(np.angle(z),axis=0)
   phases.append(p[2400:]-p[0])
   valid.append(bool(row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])))
  for i,A in enumerate(phases):
   for j,B in enumerate(phases):
    if i==j:continue
    for k in (0,1):
     if min(np.diff(A[:,k]).min(),np.diff(B[:,k]).min())<=0:continue
     w=search(A[:,k],B[:,k])
     if w:out.append(dict(site=site,i=i,j=j,k=k,valid=valid[i] and valid[j],**w))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
