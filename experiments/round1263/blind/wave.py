import numpy as np
# (start, duration, peak relative to .02)
cases={'unequal':[(128,375,.83),(603,184,.48),(869,231,.36)],'balanced':[(128,375,.83),(603,415,-.75)],'rapid':[(128,88,.7),(270,120,-.6),(424,99,.91),(670,104,-.54),(830,78,.55)]}
def field(t,key,integral=False):
 y=0
 for a,d,w in cases[key]:
  x=np.clip((t-a)/d,0,1)
  y=y+w*(d*(x/2-np.sin(2*np.pi*x)/(4*np.pi)) if integral else np.sin(np.pi*x)**2)
 return y
