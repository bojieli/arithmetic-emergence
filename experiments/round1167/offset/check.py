"""Check every recorded cell with independent interpolation at endpoints or midpoints."""
from evalz import *
import csv
from scipy.optimize import brentq
def independent(u,Z):
 j=int(np.floor(Z*2));x=2*Z-j
 a=u[:,33+j:41+j].copy()
 for k in range(1,8):
  f=x-np.arange(-3,5-k)
  a=((k-f)*a[:,:-1]+f*a[:,1:])/k
 z=a[:,0]
 d=np.angle(z[:-1]/z[1:])
 amp=min(abs(z[2000:]))/abs(z[0])
 if amp<.05 or d.min()<=0 or d.max()>=np.pi:return None
 return np.r_[0,np.cumsum(d,dtype=np.longdouble)].astype(float)
def verify(z,aligned,flag,i,j):
 p=independent(q[0],z);r=independent(q[1],z*s)
 if p is None or r is None:
  assert flag!='pass'
  return
 assert flag!='invalid'
 r-=z*m*.5*aligned
 if flag=='fail':
  y=PchipInterpolator(p,t)(r[[i,j]])
  assert abs((y[1]-y[0])/(s*(j-i))-1)>.0005-1e-12
 if flag=='pass':
  a=PchipInterpolator(p,t)(r[2000:])
  for sign in [-1.,1.]:
   v=sign*(a-T[2000:])-500e-6*T[2000:]
   assert max(v[1155:]-np.minimum.accumulate(v[:-1155]))<1e-9
def check(name):
 a=name.endswith('aligned');edge=-8.
 with open(name+'.csv') as f:rows=list(csv.DictReader(f))
 for row in rows:
  lo,hi=float(row['lo']),float(row['hi']);assert lo==edge and hi>lo
  edge=hi
  verify((lo+hi)*.5,a,row['status'],int(row['i']),int(row['j']))
 assert edge==8
 print(name,len(rows),'cell centers checked')
if __name__=='__main__':
 for f in ['aligned','zeroed']:check(f)
 for l,h in [(3,3.3),(3.5,3.8)]:
  u=brentq(lambda a:best(a)-500,l,h,xtol=1e-9)
  print('crossing',u,best(u,True,True))
