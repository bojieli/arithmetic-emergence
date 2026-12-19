from base import *
from concurrent.futures import ThreadPoolExecutor
def test(m):
 raw=[]
 for g in ['0']+sgn:
  p=prefix(m,g)
  q=np.load(p+'.npy',mmap_mode='r')
  e=q[:,:4].sum(1)
  corr=e-float(g)*.5080384924246152*q[:,4]+.5*.5080384924246152*float(g)**2*2*np.pi*np.where(r==0,.25,r)[:,None]
  raw.append((np.loadtxt(p+'.txt')[:,1],e,corr))
 def one(R):
  out=[]
  for sub in [1,2]:
   x=np.array([track(q[sub],q[0],R)[0] for q in raw])
   for lo in [40,60]:
    l=slice(lo,241-lo)
    v=np.polyfit(t[l],x[0,l],1)[0]
    a=2*np.polyfit(t[l],(x[1,l]-x[2,l])/.0006,2)[0]
    out.append(a/(v*v-U*U)-1)
  return [R,*out]
 with ThreadPoolExecutor(3) as pool:
  y=np.array(list(pool.map(one,range(34,71,2))))
 np.savetxt('radii'+m+'.txt',y)
 print(m,'pass out of',len(y),np.sum(abs(y[:,1:])<.02,0),'rms',np.sqrt(np.mean(y[:,1:]**2,0)),flush=True)
for m in ['.48','.40']:test(m)
