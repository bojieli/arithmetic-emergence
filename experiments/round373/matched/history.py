exec(open('score.py').read().split('rows=[]')[0])
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
t=np.arange(247);m=t>=123
rate=lambda z:np.polyfit(t[m],np.asarray(z)[m],1)[0]
for (r,a,dt,u),x in sorted(d.items()):
 if u=='0':continue
 b,br=inspect(d[r,a,dt,'0']);z,zz=inspect(x)
 ok=z['core']>.8 and z['width_ratio']<1.5 and z['damping_margin']>0
 v=z['late']['W'];rat=rate(zz['phase'])/rate(br['phase'])
 values=[]
 for frame in ['W','coreW','Wenergy']:
  for width in [15,31,61]:
   w=savgol_filter(zz[frame],width,2)
   tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(w)**2))]
   pred=rate(CubicSpline(t,br['phase'])(tau))/rate(br['phase'])
   values.append(rat-pred)
 print(x['name'],int(ok),*np.round([rat-np.sqrt(1-v*v),values[1],min(values[:3]),max(values[:3]),values[4],values[7]],8))
