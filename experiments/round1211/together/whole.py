import numpy as np,csv
from scipy.interpolate import PchipInterpolator
out=[]
for h in [.125,.0625]:
 for kind in [1,2]:
  q,r=[np.loadtxt(f'data/extra_{h}_{k}.dat')[:1441] for k in [kind,0]]
  t=q[:,0];x=q[:,6];tau=np.r_[0,np.cumsum(np.sqrt(1-(np.diff(x)*4)**2/.95)*.25)]
  g=x*np.exp(-.5*(x/96)**2)*np.sin(np.pi*t/128)**2/128;g[t>=128]=0
  mult=np.sqrt(1-g) if kind==1 else 1-g/2
  adj=np.r_[0,np.cumsum(np.diff(tau)*(mult[1:]+mult[:-1])/2)]
  ages=[]
  for j in [7,11]:
   def phase(d):
    z=d[:,j]-1j*d[:,j+1]
    return np.unwrap(np.angle(z/z[0]))
   ages.append(PchipInterpolator(phase(r),t,extrapolate=False)(phase(q)))
  for label,u in [('path',tau),('local',adj)]:
   i,l=np.where(u[None,:]-u[:,None]>=32)
   def rate(z):return 1e6*(z[l]-z[i])/(u[l]-u[i])
   def peak(z):return z[np.argmax(abs(z))]
   e,f=[rate(a-u) for a in ages]
   row=dict(h=h,kind=kind,law=label,expected=u[-1],first=ages[0][-1],second=ages[1][-1],light=peak(e),heavy=peak(f),gap=peak(f-e))
   print(row);out.append(row)
with open('whole.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
