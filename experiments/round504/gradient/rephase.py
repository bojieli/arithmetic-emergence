from pathlib import Path
from run import profiles
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
import csv,numpy as np
from collections import defaultdict
groups=defaultdict(list)
for r in csv.DictReader(open('retarded.csv')):
 if r['width']!='40' or r['start']!='900':continue
 p=r['p'];side=int(r['side'])
 base='compact/'+'_'.join(r[k] for k in 'p D j kind h dt T'.split())
 with np.load(base+'_'+str(side)+'.npz') as f:
    x,v,phi,rest=[f[k] for k in ['x','v','phi','rest']]
 with np.load(base+'_'+str(1-side)+'.npz') as f:
    y,u=f['x'],f['v']
 t=np.arange(len(x))
 ret=t.astype(float)
 for _ in range(15):ret=t-np.abs(x-np.interp(ret,t,y))
 beta=(2*side-1)*np.interp(ret,t,u,left=0.)
 rho=1-profiles[p[1-side]][1]*np.sqrt(1-beta**2)/((t-ret)*(1-beta))
 tau=cumulative_trapezoid(rho*np.sqrt(1-v*v),t,initial=0)
 g=t>=900
 slope=lambda a:np.polyfit(t[g],a[g],1)[0]
 residual=slope(phi-CubicSpline(t,rest)(tau))/slope(rest)
 groups[(p[::1-2*side],r['kind'],r['h'],r['dt'])].append([(residual-float(r['corrected']))*1e6,residual*1e6])
for key in sorted(groups):
 a=np.array(groups[key])
 print(*key,'reference change ppm %.5f maxabs %.5f residual mean %.5f sd %.5f'%(a[:,0].mean(),abs(a[:,0]).max(),a[:,1].mean(),a[:,1].std()))
