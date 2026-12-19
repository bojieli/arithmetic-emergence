import numpy as np,csv
from scan import scan,nesting,data,pairs,base,write
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
paths=[];results=[];proof=[]
@lru_cache(None)
def get(tag,mode):
 d=np.load('acquired/'+tag+'.npz')
 T,h,dt,v,b=np.load(base/(tag+'.npz'))['params']
 if mode in ('smooth','receiver'):
  z=d[mode];q=d[mode+'q']
  p=np.r_[0,np.cumsum((b*np.angle(q[:-1]*q[1:].conj()))%(2*np.pi))]
  tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(z)**2))]
  amp=min(abs(q[2000:]))/abs(q[0])
  assert np.min(np.diff(p))>0 and np.max(p[12:]-p[:-12])<2*np.pi and amp>.05
 else:
  p,tau=data(tag,'observed')
  z=np.load(base/(tag+'-centroid.npz'))['center']
  q=np.load('raw/'+tag+'.npz')['q'];amp=min(abs(q[2000:]))/abs(q[0])
 age=tau[-1]-tau[2000]
 inert=np.hypot(0,len(tau)-2001)
 inert=np.sqrt(inert**2-(z[-1]-z[2000])**2)
 vel=np.diff(z)[2000:]
 indices=np.arange(len(z))
 moved=np.diff(np.floor(v*indices/h+.5))[2000:]!=0
 paths.append(dict(name=tag,mode=mode,n=len(z),age=age,peak=max(abs(vel)),sigma=np.std(vel),straight=inert,penalty=(inert/age-1)*1e6,offset=max(abs(z-v*indices)),amp=amp,increment=np.min(np.diff(p)),gap12=np.max(p[12:]-p[:-12]),on=vel[moved].mean() if moved.any() else 0,off=vel[~moved].mean(),**{k:float(d[k]) for k in ['budget','slack','width','initial']}))
 return p,tau
def run():
 for rest,name in pairs:
  for mode in ['observed','smooth','receiver']:
   p,s=get(rest,mode);q,t=get(name,mode)
   r=PchipInterpolator(p,s,extrapolate=False)(q)
   assert np.isfinite(r).all()
   ppm=lambda i,j:1e6*((r[j]-r[i])/(t[j]-t[i])-1)
   for gap in [1000,3000]:
    row=dict(rest=rest,name=name,mode=mode,gap=gap)
    summary=dict(**row,whole=ppm(2000,-1),early=ppm(2000,5000),late=ppm(5000,-1),**scan(r,t,gap))
    results.append(summary)
    if mode=='observed' or gap>1000:continue
    x=nesting(p,q,s,t,gap);y=nesting(q,p,t,s,gap)
    wit=dict(**row,outer=rest if x>=y else name,**dict(zip('bound a b i j outerage innerage left right'.split(),max(x,y))))
    proof.append(wit)
    print(name,mode,*[round(summary[k],3) for k in ('whole','early','late','worst')],summary['bad'],wit['outer'],round(wit['bound'],3),flush=True)
 write('more',results);write('extra',proof);write('paths',paths)
if __name__=='__main__':run()
