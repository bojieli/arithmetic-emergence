from design import *
from numpy.polynomial.chebyshev import chebfit,chebval
for idx,m in enumerate([m1,mc]):
 design(m,256,.2,48,26,1,17,True)
 z=np.load(f'wit{m}_256_1.npz')
 y=z['q']/np.sqrt(z['a'])
 for deg in (6,8,10,12,14):
  x=z['k']*10-1
  co=np.round(chebfit(x,y/((x+1)),deg),4)
  q=chebval(x,co)*(1+x)*np.sqrt(z['a'])
  t=np.arange(129)
  M=z['M']
  ret=np.sum(abs(M@(q[:,None]*np.exp(-1j*np.outer(z['w'],t))))**2,axis=0)/np.sum(q*q)
  print(deg,ret.min(),co)
