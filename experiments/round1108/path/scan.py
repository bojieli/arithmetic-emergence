import csv
import numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
from functools import lru_cache
base=Path('../../round1103/moving/compact')
pairs=[('rest','moving'),('rest','match'),('tr','tm'),('tr','tmatch'),('timer','timem'),('timer','timematch'),('wider','widem'),('wider','widematch'),('finer','finem'),('symr','symm'),('freer','freem'),('rest','minus')]
records=[]
def write(name,rows):
 with open(name+'.csv','w') as g:
  w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
@lru_cache(None)
def data(tag,mode):
 src=np.load(base/(tag+'.npz'))
 T,h,dt,v,b=src['params']
 t=np.arange(8001)
 if mode=='observed':
  arc=np.load(base/(tag+'-centroid.npz'))
  raw=np.load('raw/'+tag+'.npz')
  z=arc['center']
  assert np.max(abs(z-raw['z']))<1e-9
  p=arc['phase']-arc['phase'][0]
  q=raw['q']
 else:
  z=t*v
  x=src['nominal']
  q=x[:,0]+1j*x[:,1]
  p=-b*np.unwrap(np.angle(q));p-=p[0]
 vel=np.diff(z)
 assert np.max(abs(vel))<1
 tau=np.r_[0,np.cumsum(np.sqrt(1.-vel**2))] if mode=='observed' else t*np.sqrt(1-v*v)
 def calc(q):
  return np.r_[0,np.cumsum((b*np.angle(q[:-1]*q[1:].conj()))%(2*np.pi))]
 dp=max(abs(calc(q)-p))
 assert dp<2e-9
 inc=np.diff(p)
 g=max(p[12:]-p[:-12])
 assert inc.min()>0 and g<2*np.pi
 rng=np.random.default_rng(1108)
 keep=[0]
 for stop in (2000,5000,8000):
  while keep[-1]<stop:keep.append(min(stop,keep[-1]+rng.integers(1,13)))
 err=max(abs(calc(q[keep])-p[keep]))
 assert err<2e-9
 records.append(dict(name=tag,mode=mode,v=v,peak_speed=max(abs(vel)),minamp=min(abs(q[2000:]))/abs(q[0]),mininc=inc.min(),gap12=g,dp=dp,mask=err,speedstd=vel[2000:].std(),age=tau[-1]-tau[2000]))
 return p,tau
def scan(r,t,gap):
 e=(r-t)*1e6
 low=(np.inf,);high=(-np.inf,);n=0;bad=0
 for i in range(2000,len(t)):
  j=int(np.searchsorted(t,t[i]+gap))
  while j<len(t) and t[j]-t[i]<gap:j+=1
  if j>=len(t):break
  err=(e[j:]-e[i])/(t[j:]-t[i])
  n+=len(err);bad+=np.count_nonzero(abs(err)>500)
  l=np.argmin(err);u=np.argmax(err)
  low=min(low,(float(err[l]),i,int(j+l)))
  high=max(high,(float(err[u]),i,int(j+u)))
 worst=max(low,high,key=lambda x:abs(x[0]))
 return dict(n=n,bad=bad,low=low[0],high=high[0],worst=worst[0],i=worst[1],j=worst[2])
def nesting(p,q,s,t,gap):
 # Inner q, outer p. Tightest strict enclosure of q endpoints.
 a=np.searchsorted(p,q,side='left')-1
 b=np.searchsorted(p,q,side='right')
 end=np.searchsorted(b,len(p))
 outer_end=s[b[:end]]
 best=(-np.inf,)
 for i in range(2000,end):
  if a[i]<2000:continue
  j=max(np.searchsorted(t,t[i]+gap),np.searchsorted(outer_end,s[a[i]]+gap))
  while j<end and (t[j]-t[i]<gap or outer_end[j]-s[a[i]]<gap):j+=1
  if j>=end:break
  B=t[j:end]-t[i];A=outer_end[j:]-s[a[i]]
  ratio=(B-A)/(B+A);k=ratio.argmax()
  best=max(best,(float(1e6*ratio[k]),int(a[i]),int(b[j+k]),i,int(j+k),float(A[k]),float(B[k]),float(q[i]-p[a[i]]),float(p[b[j+k]]-q[j+k])))
 return best
def run():
 results=[];proof=[]
 for rest,name in pairs:
  for mode in ['observed','nominal']:
   p,s=data(rest,mode);q,t=data(name,mode)
   r=PchipInterpolator(p,s,extrapolate=False)(q)
   assert np.isfinite(r).all()
   ppm=lambda i,j:1e6*((r[j]-r[i])/(t[j]-t[i])-1)
   for gap in [1000,3000]:
    row=dict(rest=rest,name=name,mode=mode,gap=gap)
    summary=dict(**row,whole=ppm(2000,8000),early=ppm(2000,5000),late=ppm(5000,8000),**scan(r,t,gap))
    results.append(summary)
    if mode=='nominal':continue
    x=nesting(p,q,s,t,gap);y=nesting(q,p,t,s,gap)
    wit=dict(**row,outer=rest if x>=y else name,**dict(zip('bound a b i j outerage innerage left right'.split(),max(x,y))))
    proof.append(wit)
    print(name,gap,*[round(summary[k],3) for k in ('whole','early','late','worst')],summary['bad'],wit['outer'],round(wit['bound'],4),flush=True)
 write('results',results);write('witnesses',proof);write('records',records)
if __name__=='__main__':run()
