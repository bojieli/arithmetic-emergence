import numpy as np,glob
from scipy.optimize import minimize_scalar
for p in sorted(glob.glob("swap?.txt")+glob.glob("swx_*.txt")):
 t,y,power,mag,E,amp,w=np.loadtxt(p).T
 i=(t>=50000)&(t<=1500000)
 print(p,'E min start end',E.min(),E[0],E[-1], 'amp min max',amp.min(),amp.max(),'1pct',t[E<.99*E[0]][:1],'10pct',t[E<.9*E[0]][:1],'overflow',t[~np.isfinite(mag)][:1])
 coef=np.polyfit(t[i]/t[i][-1],y[i],3)
 z=6*coef[0]/coef[-2]
 print('phase slope',coef[-2]/t[i][-1],'cubic fraction',z/6,'rate',np.sqrt(complex(z))/t[i][-1])
 for high in [1e6,1.5e6,2e6,2.5e6,3e6]:
  if high>t.max():continue
  j=(t>=50000)&(t<=high)
  def err(k):
   f=np.sinh(np.sqrt(complex(k))*t[j]/1e6).imag if k<0 else np.sinh(np.sqrt(k)*t[j]/1e6)
   return np.var(y[j]-f*np.cov(y[j],f,ddof=0)[0,1]/np.var(f))/np.var(y[j])
  a=minimize_scalar(err,bounds=(-.3,.3),method='bounded')
  print('through',int(high),'rate',np.sqrt(complex(a.x))*1e-6,'relative variance',a.fun)
for p in sorted(glob.glob('swaptan?.txt')):
 t,E50,E100,E200,_,y,*rest=np.loadtxt(p,skiprows=1).T
 print(p,t[-1],'E100 min',E100.min(),'N',y[0],y[-1],y.min(),y.max(),'slope',np.polyfit(t[t>5000],y[t>5000],1)[0])
