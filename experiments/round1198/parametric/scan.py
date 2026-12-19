import check as c
import numpy as np
N=12
for delta in np.arange(11)/100:
    c.r=2*np.sqrt(c.B)*np.sin(np.pi/N)*(1+delta)
    print('delta',delta,'r',c.r)
    c.test(N,'gap',1e-10)
c.r=2*np.sqrt(c.B)*np.sin(np.pi/N)*1.03
print('refine r fixed',c.r)
for n in [12,24,48]:
    c.test(n,'gap',1e-12)
