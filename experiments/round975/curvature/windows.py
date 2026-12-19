import sys,os,numpy as np
sys.path.insert(0,'../../round945/impulse')
from score import reference,c,demod,CubicSpline
os.chdir('../../round945/impulse')
def series(q,law):
 a=np.loadtxt(f'{law}_{q}200_.04_720_2.txt').reshape(721,2,3,10)[:,0,1]
 b=reference(q,1)
 y=CubicSpline(b[:,6],np.arange(len(b)),extrapolate=False)(a[:,6])
 x,v,_=demod(a[:,3]/c,a[:,6])
 return np.c_[x,1e6*(y-np.arange(721)),np.cumsum(-.5e6*v*v),np.cumsum(-.125e6*v**4)]
for q in 'lmp':
 A,B=[series(q,l) for l in ['low','high']]
 for l,r in [(480,680),(480,580),(580,680),(500,700),(490,670),(460,660)]:
  t=np.arange(l,r+1)
  def fit(z):return np.polyfit(t,z[t],1)[0]
  a,b=fit(A),fit(B)
  w=(b[0]/a[0])**2
  print(q,l,r,'actual vs integrated quadratic and quartic contributions',*(b-w*a)[1:])
