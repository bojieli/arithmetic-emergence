from pathlib import Path
from estimator import *
def graph():
 g=np.zeros((125,125),dtype=bool)
 for i in range(125):
  y,x,z=i//25,i//5%5,i%5
  for j in (25*y+5*((x+1)%5)+z,25*((y+1)%5)+5*x+(z+x)%5):
   g[i,j]=g[j,i]=True
 return g
if __name__=='__main__':
 for f in sorted(Path('results').glob('*/*.out'))[:1]:
  t=np.loadtxt(f)[1::2,6:].reshape(-1,3,125)
  h=float(f.name.split('_')[1])
  X,Y=design(t,h)
  print(f,np.max(abs(X@graph()-Y)),np.linalg.svd(X,compute_uv=False)[::10])
  for c in (1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-10):
   a,r,gap=estimate(t,h,c)
   print(c,r,gap,(a!=graph()).sum())
