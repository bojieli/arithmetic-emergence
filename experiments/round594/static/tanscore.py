import glob,numpy as np
from scipy.optimize import minimize_scalar
from scipy.ndimage import uniform_filter1d
for name in sorted(glob.glob('tan?.txt')):
 d=np.loadtxt(name,skiprows=1)
 t=d[:,0];x=d[:,-1]/d[0,-1]
 idx=np.argmin(uniform_filter1d(x,33)[:int(60000/(t[1]-t[0]))])
 print(name,'minimum',t[idx],x[idx],'amp at 96000',x[np.argmin(abs(t-96000))],'last',x[-1],'nonlin max error to 60k',np.max(abs((d[:,-1]-d[:,-2])[t<60000]))/d[0,-1],'E100 min',d[:,3].min())
 for last in [40000,60000,100000]:
  y=x[t<last]**2
  def score(k):
   th=2*t[t<last]*1e-5*k
   A=np.stack([np.ones_like(th),np.cos(th),np.sin(th)],axis=1)
   return np.mean((A@np.linalg.lstsq(A,y,rcond=None)[0]-y)**2)
  fit=minimize_scalar(score,bounds=(2.,5.),method='bounded')
  print(last,'rate',fit.x*1e-5,'r2',1-fit.fun/y.var())
