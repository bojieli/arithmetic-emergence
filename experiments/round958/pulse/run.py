import numpy as np,sys,subprocess
sys.path.insert(0,'../../round942/front')
from sample import ids,tour,c
assert tour.shape==(125,125)
for n,step in [(1500,.14),(3000,.14),(6000,.14),(3000,.07)]:
 for k in [0,10]:
  h=6/n
  nt=int(np.ceil(2/step/h))
  b=subprocess.check_output(['./pulse',str(n),str(nt),str(k)],input=ids.astype('i').tobytes()+tour.astype('d').tobytes())
  a=np.frombuffer(b,'d').reshape(n,125)
  assert np.isfinite(a).all()
  y=a.mean(1)
  x=(np.arange(n)-n//2)*h
  target=.963176931 if k else c
  z=.5*np.maximum(0,1-((abs(x)-2*target)/.35)**2)**6
  def peak(y):
   i=np.argmax(y[n//2:])+n//2
   r=.5*(y[i-1]-y[i+1])/(y[i-1]+y[i+1]-2*y[i])
   return (x[i]+h*r)/2
  print(n,nt,k,'speed ±, error, outside fraction, amplitude',peak(y),peak(np.roll(y[::-1],1)),np.linalg.norm(y-z)/np.linalg.norm(z),np.sum(y[abs(x)>.35+2*c+.04]**2)/(y@y),max(y),flush=True)
  np.savez(f'pulse{n}_{nt}_{k}.npz',x=x,y=y,target=z)
