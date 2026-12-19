from inverse import *
from scipy.interpolate import PchipInterpolator
import sys
def raw(f,n):
 d=np.load(f/(n+'.npz'))
 a=d['nominal']
 x=-np.unwrap(np.angle(a[:,0]+1j*a[:,1]))
 assert len(x)==8001 and np.all(np.diff(x)>0)
 return x-x[0],np.arange(len(x))*np.sqrt(1-d['params'][3]**2)
def score(t,u):
 w=(-1.,)
 for i in range(len(t)):
  j=np.searchsorted(t,t[i]+1000)
  if j>=len(t):break
  e=1e6*((u[j:]-u[i])/(t[j:]-t[i])-1)
  k=np.argmax(abs(e))
  w=max(w,(float(abs(e[k])),i,j+k))
 return round(w[0],4)
if __name__=='__main__':
 d=np.load('controlled359.npz')
 group=cases[0][:-1]+cases[1][:-1]
 tabs={'REST':average(['symr','tr']),'MEAN':average(group),'GRAPH':(d['x'],d['y']),'SINGLE':get('symr'),'BASE':get('rest')}
 h=Path('../../round1103/moving/compact')
 refs=[raw(h,n) for n in ['symr','tr']]
 f=Path(sys.argv[1])
 ref='rest' if (f/'rest.npz').exists() else 'fullrest'
 inv=PchipInterpolator(*raw(f,ref),extrapolate=False)
 for n in [ref,'native','matched','axial']:
  if not (f/(n+'.npz')).exists():continue
  p,t=[a[2000:] for a in raw(f,n)]
  direct=inv(p)
  assert np.isfinite(direct).all()
  for key,(x,y) in tabs.items():
   ok=(p>=x[0])&(p<=x[-1])
   print(n,key,sum(ok),score(t[ok],np.interp(p[ok],x,y)),score(t[ok],direct[ok]))
  if p[-1]<=min(x[-1] for x,y in refs):
   print(n,'extended',len(p),score(t,np.mean([np.interp(p,x,y) for x,y in refs],axis=0)),score(t,direct))
  else:print(n,'direct',len(p),score(t,direct))
