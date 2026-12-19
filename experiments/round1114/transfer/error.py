from receiver import *
from scipy.integrate import cumulative_trapezoid
base=Path('../../round1109/isolation/scalar')
def excess(mode):
 def load(k):
  y=np.loadtxt(base/f'v3_{k}_{mode}.txt')
  return np.interp(t,y[:,0],y[:,1])
 return load(2)-load(0)
def prediction(mode):return m*(s if mode else 1)*cumulative_trapezoid(excess(mode),initial=0)
def rms(y):return np.mean(y**2)**.5
if __name__=='__main__':
 for mode,(p,r) in enumerate([(R/'tr','rest'),(R/'tm','native'),(R/'tmatch','matched'),(S/'ax3','axial')]):
  a=wave(p);b=wave(local/r)
  for k,proxy in [('mean',excess(mode)),('phase',prediction(mode))]:
   d=(a[k]-b[k])[2000:]
   print(p,k,'corr rms error relative',np.corrcoef(d,proxy[2000:])[0,1],rms(d),rms(d-proxy[2000:]),rms(d-proxy[2000:])/rms(d))
  if not mode:continue
  x=wave(R/'tr')['phase']-prediction(0)
  y=a['phase']-prediction(mode)
  r0=wave(local/'rest')['phase'];r1=b['phase']
  age=inverse(r0,r1)
  comp=inverse(x,y)
  print('isolated vs predicted',r,1e6*(fit(r1)/fit(r0)/s-1),1e6*(fit(y)/fit(x)/s-1),windows(age)[:4],windows(comp)[:4])
  print('worst interval discrepancy before and after',windows(tau+inverse(wave(R/'tr')['phase'],a['phase'])-age)[:4],windows(tau+comp-age)[:4])
