import receiver as rc
from receiver import *
from scipy.integrate import cumulative_trapezoid
rc.s=np.sqrt(.91);rc.tau=t*rc.s
def corr(tag):
 def read(k):
  a=np.loadtxt(f'scalar/v3_{k}_{tag}.txt')
  return np.interp(t,a[:,0],a[:,1])
 return m*(rc.s if tag else 1.)*cumulative_trapezoid(read(2)-read(0),initial=0)
ref=wave(R/'tr')['phase']
for j,p in enumerate([R/'tm',R/'tmatch',S/'ax3'],1):
 for i in [0,1]:
  r=ref-i*corr(0)
  b=wave(p)['phase']-i*corr(j)
  print(p,'corrected',i,'slope ppm',1e6*(fit(b)/fit(r)/rc.s-1),'windows',windows(inverse(r,b)))
