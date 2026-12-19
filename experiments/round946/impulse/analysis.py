from score import *
from scipy.interpolate import CubicSpline
def canonical(f):
 return {(k['R'],k['lo'],k['hi'],k['it']):k for k in rows(f)}
for p in sorted(Path('high').glob('*.npz')):
 a,b=canonical(p),canonical(Path(p.name))
 print(p.name,'R, v, age rate high, err at speed high, change in v and rate vs dipole, ∆v vs converged centroid, 480–580/580–680')
 for R in [28,36,42]:
  k=(R,480,680,6)
  q=a[k]
  print(R,*np.round([q['v'],q['high_rate'],q['high_err'],q['v']-b[k]['v'],q['high_rate']-b[k]['high_rate'],q['v']-a[(R,480,680,0)]['v'],a[(R,480,580,6)]['v'],a[(R,580,680,6)]['v']],9))
for p in sorted(Path('.').glob('*_1520.npz')):
 a=canonical(p)
 print('long',p.name,'window, speed, intercept, high err, monopole and translation terms')
 for j,k in [(480,680),(900,1100),(1300,1500)]:
  q=a[(36,j,k,6)]
  print(j,*np.round([q['v'],q['lag'],q['high_err'],q['m'],q['first'],q['curv']],8))
