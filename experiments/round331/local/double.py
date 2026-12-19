import sys,os
os.environ['STENCIL']='mixed'
sys.path.insert(0,'../../round317/orient')
from predict import *
d=mul((20,12,9),1/25)
for axis in [(0.,0.,1.),d]:
 def fit(n):
  a,b=[freq(n,0,mul(axis,x))/x for x in (.7,1.4)]
  return n*n*(b*b-a*a)/(1.4**2-.7**2)
 B=(4*fit(16)-fit(8))/3
 print(axis,fit(8),fit(16),B,abs(predict(B)/predict(0.)-1))
 assert abs(B)<1e-5
