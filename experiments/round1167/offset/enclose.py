"""Adaptive numerical enclosures of all matched offsets for a frozen angle detector."""
from evalz import *
import csv
from functools import lru_cache
V=np.linalg.inv(np.vander(np.arange(-3,5),N=8,increasing=True))
assert abs(V@np.vander(np.arange(-3,5),N=8,increasing=True)-np.eye(8)).max()<1e-10
import math
binom=np.array([[math.comb(i,j) for j in range(8)] for i in range(8)])
@lru_cache(4)
def coeff(k,j):
 return q[k][:,33+j:41+j]@V.T
def cone(k,l,h):
 # intervals do not cross the 8-point stencil boundary
 z=(l+h)/2;a=1 if k==0 else s
 j=int(np.floor(2*z*a));f=2*z*a-j;r=a*(h-l)
 assert f-r>=-1e-11 and f+r<=1+1e-11
 mat=coeff(k,j)
 x=mat@(binom*f**np.maximum(np.subtract.outer(np.arange(8),np.arange(8)),0))
 u=x[:,0];M=abs(u)
 # all polynomial changes are in a disk of radius R
 R=abs(x[:,1:])@(r**np.arange(1,8))+1e-12
 rad=np.arcsin(np.minimum(R/np.maximum(M,1e-25),1))+2e-9
 rad[M<=R]=np.pi
 dp=np.angle(u[:-1]*u[1:].conj())
 err=rad[:-1]+rad[1:]
 if np.any((dp+err<0)&(dp-err>-np.pi)):return 'invalid'
 if (M[2000:]+R[2000:]).min()<.05*(M[0]-R[0]):return 'invalid'
 if (M<=R).any():return 'split'
 uncertain=phase_check(dp,err) or (M[2000:]-R[2000:]).min()<.05*(M[0]+R[0])
 if np.any(err>=np.pi/2):return 'split'
 if not k and uncertain:return 'split' 
 # Recenter wrapped increments on the allowed interval. When the
 # disk spans pi, only the lift passing through +pi can be accepted.
 lift=np.where(dp<-np.pi/2,dp+2*np.pi,dp)
 p=np.r_[0.,np.cumsum(lift)]
 # Difference from launch includes both errors, no winding ambiguity after step test.
 return p,rad+rad[0],uncertain
def phase_check(d,e):
 return np.any((d+e>=np.pi)|(d-e<=0))
def bound(p,R,r,S,sign):
 # sign = +1 for upper age. Pick smallest allowed knots and biggest query.
 shifted=p-sign*R
 target=r[2000:]+sign*S[2000:]
 i=np.searchsorted(shifted,target)-1
 assert min(i)>0 and max(i)<7999
 u=(target-shifted[i])/(shifted[i+1]-shifted[i])
 a=np.diff(p);e=R[1:]+R[:-1]
 assert min(a-e)>0
 def tangent(off,d):
  b=a[i]+d*e[i];c=a[i+off]-d*e[i+off]
  return 3*b*(b+c)/(b*b+4*b*c+c*c)
 return i+u+u*(1-u)*((1-u)*(tangent(-1,sign)-1)+u*(1-tangent(1,-sign)))+sign*1e-8
def test(l,h,aligned):
 a=cone(0,l,h);b=cone(1,l,h)
 if any(isinstance(x,str) and x=='invalid' for x in [a,b]):return 'invalid',0,0,0.
 if any(isinstance(x,str) for x in [a,b]):return 'split',0,0,0.
 p,R,_=a;r,S,uncertain=b
 if aligned:r=r-(l+h)*m*.25;S=S+(h-l)*m*.25
 y=bound(p,R,r,S,1);x=bound(p,R,r,S,-1)
 assert min(y-x)>0
 # compare every pair J-I>=1155, using prefix extrema for a necessary or sufficient bound
 L=1155
 def gap(a,b,sign):
  u=sign*(a-T[2000:])-500e-6*T[2000:]
  v=sign*(b-T[2000:])-500e-6*T[2000:]
  w=u[L:]-np.minimum.accumulate(v[:-L])
  j=np.argmax(w)+L;i=np.argmin(v[:j-L+1])
  return float(w[j-L]),int(i)+2000,int(j)+2000
 v,i,j=max(gap(x,y,1),gap(y,x,-1))
 if v>0:return 'fail',i,j,v
 v,i,j=max(gap(y,x,1),gap(x,y,-1))
 if v<0 and not uncertain:return 'pass',i,j,v
 return 'split',i,j,v
def run(aligned,eps=1e-7):
 knots=sorted(set([-8.,8.]+[j*.5/a for a in [1,s] for j in range(-16,17) if abs(j*.5/a)<8]))
 rows=[]
 def split(l,h):
  flag,i,j,slack=test(l,h,aligned)
  if flag=='split' and h-l>eps:
   m=(l+h)/2;split(l,m);split(m,h)
  else:rows.append(dict(lo=l,hi=h,status=flag,i=i,j=j,slack=slack))
 for l,h in zip(knots,knots[1:]):split(l,h)
 file=('aligned' if aligned else 'zeroed')+'.csv'
 with open(file,'w') as f:
  g=csv.DictWriter(f,fieldnames=rows[0]);g.writeheader();g.writerows(rows)
 last='';lo=-8.
 for row in rows:
  flag=row['status']
  if flag in ['invalid','fail']:flag='excluded'
  if flag!=last:
   if last:print(file,lo,row['lo'],last)
   last=flag;lo=row['lo']
 print(file,lo,8,last,'cells',len(rows),flush=True)
if __name__=='__main__':
 for a in (True,False):run(a)
