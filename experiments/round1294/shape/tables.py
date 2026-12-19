import numpy as np
from numpy.polynomial.legendre import leggauss,legvander
with open('tables.h','w') as f:
 for l in [4,6,8]:
  x,w=leggauss(2*l+1);v=legvander(x[l:],l)[:,::2]*np.sqrt(2*np.arange(0,l+1,2)+1)
  w=w[l:];w[0]*=.5
  np.testing.assert_allclose(v.T@(w[:,None]*v),np.eye(l//2+1),atol=1e-13)
  for k,a in [('V',v),('D',w[:,None]*v),('W',w)]:
   print('constexpr double %s%d[]={%s};'%(k,l,','.join(map(str,a.flatten()))),file=f)
