import numpy as np
cases={'wide':[(160,766,-.95)],'opposed':[(137,345,.84),(611,465,-.81)],'irregular':[(134,191,-.68),(363,250,.92),(679,156,.63),(875,206,-.97)]}
def field(t,key,integral=False):
 y=0
 for a,d,w in cases[key]:
  x=np.clip((t-a)/d,0,1)
  y=y+w*(d*(x/2-np.sin(2*np.pi*x)/(4*np.pi)) if integral else np.sin(np.pi*x)**2)
 return y
