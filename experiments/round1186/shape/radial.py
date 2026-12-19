import numpy as np,subprocess
from pathlib import Path
g=np.sqrt(1.25);W=70;f=.5*(1+1/g)
shapes=dict(rest=(W,1),phasevol=(W*g**(1/3),f),phasecurv=(W*np.sqrt(3/(2+1/g**2)),f),ratevol=(W*g**(1/3),1),ratecurv=(W*np.sqrt(3/(2+1/g**2)),1),reduced=(W,f))
if __name__=='__main__':
 from concurrent.futures import ThreadPoolExecutor
 def run(arg):
  k,key=arg
  w,a=shapes[key];s=f'{k}-{key}'
  b=subprocess.check_output(['./radial',str(k),str(w),str(a)])
  x=np.frombuffer(b,dtype=float).reshape(8001,10);assert np.isfinite(x).all()
  z=x[:,5*k-5]+1j*x[:,5*k-4]
  np.save(s+'.npy',z)
  print(s,w,a,'min amp',min(abs(z[2000:]))/abs(z[0]),'min step',min(np.angle(z[:-1]/z[1:])),flush=True)
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,[(k,key) for key in shapes for k in [1,2]]))
