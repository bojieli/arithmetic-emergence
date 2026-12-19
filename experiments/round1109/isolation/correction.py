from receiver import *
from scipy.integrate import cumulative_trapezoid
def delta(mode,tag,h=8):
 def load(idx):
  y=np.loadtxt('scalar/%d_%d_%d.txt'%(h,idx,tag))
  assert y[-1,0]==8000 and y[0,0]==0
  return np.interp(t,y[:,0],y[:,1])
 return load(mode)-load(0)
def scalar(mode,tag,h=8):
 return m*(s if tag else 1)*cumulative_trapezoid(delta(mode,tag,h),initial=0)
if __name__=='__main__':
 for mode,k in enumerate(['primary','symmetric','wider'],1):
  for tag in [1,2]:
   x=wave(cases[k][0]);y=wave(cases[k][tag])
   r=x['phase']-scalar(mode,0)
   z=y['phase']-scalar(mode,tag)
   print('corrected',k,tag,'slope ppm',1e6*(fit(z)/fit(r)/s-1),'windows',windows(inverse(r,z)))
