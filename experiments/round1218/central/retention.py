from jobs import *
import numpy as np
for key in tasks():
 if key[-1]==0:continue
 a=np.loadtxt(name(*key))
 t=a[:,0]
 e=a[:,9]
 print(key,e[512],e[832],e[-1],*(t[np.flatnonzero(e<y)[0]] if np.any(e<y) else '-' for y in [.8,.7,.6,.5]))
