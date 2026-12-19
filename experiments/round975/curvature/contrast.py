import os,sys
sys.path.insert(0,'../../round945/impulse')
from score import measure
os.chdir('../../round945/impulse')
print('aperture clock actual quadratic square-root inferred v4 coefficient')
for j in [1,0,2]:
 for q in 'lmp':
  u,a=measure('low',q,j)
  v,b=measure('high',q,j)
  w=(v/u)**2
  def exact(x):return -1e6*x*x/(1+(1-x*x)**.5)
  print([28,36,42][j],q,b-w*a,0,exact(v)-w*exact(u),(b-w*a)/(1e6*v*v*(v*v-u*u)))
