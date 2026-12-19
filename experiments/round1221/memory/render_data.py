from run import *
from scipy.interpolate import PchipInterpolator
import csv
h=.125;a=.0625
rest=np.load(name(h,a,1,0))['q']
out=[]
for r in [.8,1.25]:
 q=np.load(name(h,a,r,0))['q']
 def ages(k):
  def p(z):return np.unwrap(np.angle(z[:,k]-1j*z[:,k+1]))
  return PchipInterpolator(p(rest),rest[:,0],extrapolate=False)(p(q))
 s=ages(7);b=ages(11)
 for j in range(0,961,8):
  t=q[j,0]
  out.append((r,t,q[j,6],q[j,15],s[j]-t,b[j]-t,q[j,16]))
with open('illustration.csv','w') as f:
 w=csv.writer(f);w.writerow(['r','time','path','background','first','second','centroid']);w.writerows(out)
