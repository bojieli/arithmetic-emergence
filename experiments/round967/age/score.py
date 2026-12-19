import sys,numpy as np
sys.path.insert(0,'../../round950/age')
from ages import load,read_age,iso
from scipy.integrate import cumulative_trapezoid
def ref(h):
 t=np.arange(round(1080/h)+1)*h
 x=np.zeros_like(t)
 for a,w,d in [(190,.6,70),(357,-1,50),(542,.4,90)]:
  for b,s in [(a,-1),(a+120,1)]:
   u=np.clip(.5+(t-b)/d,0,1)
   x+=s*w*.0031655*u**3*(10+u*(-15+6*u))
 return 1e6*cumulative_trapezoid(x,t,initial=0)[::round(1/h)]
y=ref(.01)
assert max(abs(y[707:]))<1e-6 and max(abs(ref(.02)-y))<.01
def rms(x):return np.sqrt(np.mean(x**2,axis=tuple(range(x.ndim-1))))
for k in [0,1]:
 for q in 'lmp':
  assert np.max(abs(read_age(iso(q,k),q,k)[:1073]))<.001
 print('control',k,'peak',max(abs(y)),flush=True)
 if '--test' in sys.argv:continue
 a=np.array([[load('938/triple/'+tag,q,1080,k) for q in 'lmp'] for tag in ['pair','inverse']])
 err=a-np.array([1,-1])[:,None,None,None]*y[None,None,:,None]
 for lo,hi in [(155,707),(708,788),(992,1072)]:
  f=err[:,:,lo:hi+1].mean(2)
  b=rms(f);d=rms(f[:,1:]-f[:,:1])
  print('site window',k,lo,hi,'signed',f,'odd',(f[0]-f[1])/2,'even',f.mean(0),'sample rms',rms(err[:,:,lo:hi+1]),'mean rms',b,'differential',d,'passes',b[1]<b[0]/2,d[1]<d[0]/2,abs(f[:,:,1]).max()<100)
