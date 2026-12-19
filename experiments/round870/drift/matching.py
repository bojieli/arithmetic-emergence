from harmonic import *
def matched(tag,p,dt):
 q=np.load(f'{tag}_{dt}.npz')
 I=(t>=720)&(t<=8280)
 u=np.exp(-2j*np.pi*t/p)
 def landmarks(v,ph):
  a=smooth((v-v[I].mean())*u,.4*p)
  theta=t*2*np.pi/p+np.unwrap(np.angle(a))
  theta-=2*np.pi*round((np.mean(theta[I]-t[I]*2*np.pi/p))/(2*np.pi))
  assert np.all(np.diff(theta[I])>0)
  return theta,smooth(ph,30)
 A=[landmarks(a,v) for a,v in zip(q['norm'],q['phase'])]
 diffs=[]
 for s in np.arange(16)/16:
  j=(np.arange(-1,20)+s)*2*np.pi
  j=j[(j>max(a[I][0] for a,v in A))&(j<min(a[I][-1] for a,v in A))]
  slopes=[]
  for a,v in A:
   ticks=np.interp(j,a[I],t[I]);angles=np.interp(ticks,t,v)
   slopes.append(slope(ticks,angles))
  f,g,h=slopes
  diffs.append([(g-h)/2/f*1e6,(g+h-2*f)/2/f*1e6,(g/f-1)*1e6])
 print(tag,dt,'odd even positive min median max',np.round(np.percentile(diffs,[0,50,100],axis=0),4))
for dt in [.125,.0625]:
 for tag,p in periods.items():
  if Path(f'{tag}_{dt}.npz').is_file():matched(tag,p,dt)
