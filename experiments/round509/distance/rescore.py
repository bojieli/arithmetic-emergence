from pathlib import Path
import numpy as np,csv
from scipy.integrate import cumulative_trapezoid
from run import profiles
errs=[]
for row in csv.DictReader(open('retarded.csv')):
 if row['width']!='40':continue
 p=row['p'];side=int(row['side'])
 path='compact/'+'_'.join(row[key] for key in 'p D j kind h dt T'.split())
 own=np.load(path+'_'+str(side)+'.npz')
 other=np.load(path+'_'+str(1-side)+'.npz')
 x,v,phi,rest=map(own.get,('x','v','phi','rest'))
 y,u=map(other.get,('x','v'))
 t=np.arange(len(x))
 ret=t.astype(float)
 for _ in range(15):ret=t-np.abs(x-np.interp(ret,t,y))
 g=(t>=int(row['start']))&(t<=int(row['end']))
 assert min(ret[g])>=0
 beta=(2*side-1)*np.interp(ret,t,u)
 rho=1-profiles[p[1-side]][1]*np.sqrt(1-beta**2)/((t-ret)*(1-beta))
 rate=lambda y:np.polyfit(t[g],y[g],1)[0]
 obs=rate(phi)/rate(rest)-1
 pred=rate(cumulative_trapezoid(rho*np.sqrt(1-v*v),t,initial=0))-1
 errs.append(abs(obs-pred-float(row['corrected'])))
print(len(errs),'max residual discrepancy',max(errs))
