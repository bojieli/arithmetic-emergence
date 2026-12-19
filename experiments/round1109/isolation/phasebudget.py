"""Independent decomposition of predicted boundary contributions before inversion."""
from correction import *
from scipy.interpolate import PchipInterpolator
for i,k in enumerate(['primary','symmetric','wider'],1):
 for j in [1,2]:
  R=wave(cases[k][0])['phase'];Z=wave(cases[k][j])['phase']
  r=R-scalar(i,0);z=Z-scalar(i,j)
  actual=inverse(R,Z)
  _,a,b,*_=windows(actual)
  ppm=lambda q:1e6*((q[b]-q[a])/(tau[b]-tau[a])-1)
  clean=ppm(inverse(r,z))
  ref=ppm(inverse(R,z))-clean
  mov=ppm(inverse(r,Z))-clean
  print(k,j,'window',a,b,'actual',ppm(actual),'clean',clean,'ref increment',ref,'moving increment',mov,'sum residual',ppm(actual)-clean-ref-mov)
