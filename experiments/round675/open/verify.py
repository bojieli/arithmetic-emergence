import numpy as np
for g,c in [('pilot','ell'),('half','half')]:
 a,b=[np.loadtxt(f+'.txt')[:,:8] for f in [g,'../../round673/open/'+c]]
 print(g,a.shape,np.max(abs(a-b),axis=0));assert a.shape==b.shape==(31,8) and np.allclose(a,b,rtol=1e-7,atol=1e-10)
