import numpy as np
from scipy.interpolate import PchipInterpolator
def peak(y):
 best=(-1.,)
 for i in range(2001):
  q=1e6*(y[i+1000:]-y[i])/np.arange(1000,3001-i)
  k=np.argmax(abs(q))
  best=max(best,(float(abs(q[k])),float(q[k]),i+5000,int(i+6000+k)))
 val,a,b=best[1:]
 assert 5000<=a<b<=8000 and b-a>=1000 and abs((y[b-5000]-y[a-5000])*1e6/(b-a)-val)<1e-9
 return val,a,b
def measure(g,s):
 pre=('../../round1121/plateau/data/f' if g=='f' else '../../round1127/similarity/data/m')+'_1_0.05_'
 def arg(z):
  p=-np.unwrap(np.angle(z))
  assert np.min(np.diff(p))>0 and len(p)==80101
  return p-p[0]
 x=np.fromfile(pre+'0_0.bin',complex)
 p=arg(x)
 ix=slice(50000,80001,10)
 inv=PchipInterpolator(p,np.arange(len(p))/10,extrapolate=False)
 out=[]
 for a in [.001,.0005,.00025]:
  head=pre if a==.001 else 'data/'+g+'_'
  y=[inv(arg(np.fromfile(head+str(b)+'_'+str(s)+'.bin',complex))[ix]) for b in [a,-a]]
  assert np.isfinite(y).all()
  out.append((y[0]-y[1])*(.0005/a))
 k=1 if g=='f' else 2
 z,w=np.fromfile(f'data/t{k}_{s}.bin',complex).reshape(-1,2).T
 print('reference',g,s,max(abs(x-z)))
 assert max(abs(x-z))<1e-9
 dp=-(w/z).imag
 out.append(inv.derivative()(p[ix])*(dp[ix]-dp[0]))
 return np.array(out)
for s in [200,600]:
 d=measure('m',s)-measure('f',s)
 for i,y in enumerate(d):
  print(s,i,'peak',peak(y),'full',1e6*(y[-1]-y[0])/3000,'vs original',peak(y-d[0]),'vs tangent',peak(y-d[-1]))
