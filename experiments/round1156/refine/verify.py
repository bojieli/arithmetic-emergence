"""Independent rate certificates by prefix minima. Angles from adjacent ratios."""
import sys, csv
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from factorial import loc, cases
t=np.arange(8001)
def check(k):
 out='k'+str(k)+('-actual' if Path('k'+str(k)+'-actual-intervals.csv').exists() else '-forecast')
 with open(out+'-intervals.csv') as f: rows=list(csv.DictReader(f))
 def phi(z):
  p=z[:,5*k-5]+1j*z[:,5*k-4]
  return np.r_[0,np.cumsum(np.angle(p[:-1]/p[1:]),dtype=np.longdouble)].astype(float)
 def get(name):return phi(np.load(str(loc(name))+'-modes.npz')['nominal'])
 def age(a):return PchipInterpolator(a[0],t)(a[1])
 def combine(p,q,r,s,n):return (4*n*s-4*q-n*r+p)/(3*(n-1))
 S=np.sqrt(1-(.5 if k==1 else .3)**2);target=t*S
 U,T,X=[np.array(list(map(get,paths))) for paths in cases[k][:3]]
 u,w,x=map(age,[U,T,X]);b=age(T+X-U);a=w+x-u
 d=dict(original=u,time=w,space=x,phase_forecast=b,age_forecast=a,forecast_gap=target+b-a)
 if '-actual' in out:
  J=np.array(list(map(get,cases[k][3])))
  j=age(J);d.update(joint=j,phase_error=target+j-b,age_error=target+j-a)
  for n,g in [('original',u),('time',w),('space',x)]:d['joint_minus_'+n]=target+j-g
  if k==2:
   R=phi(np.fromfile('../../round1149/joint/radial.bin').reshape(-1,10))
   d['radial_minus_full']=target+age([R,J[1]])-j
  for o in (2,4):
   n=2**o
   c=age(combine(U,T,X,J,n));e=combine(u,w,x,j,n)
   d['conditional'+str(o)]=c
   d['conditional_age'+str(o)]=e
   d['conditional_gap'+str(o)]=target+c-e
   d['interaction'+str(o)]=target+c-age(combine(U,T,X,T+X-U,n))
 assert len(rows)==len(d)*2
 maxerr=0
 for row in rows:
  A=d[row['name']];gap=float(row['gap'])
  dur=int(np.ceil(gap/S));j=t[2000+dur:]
  assert int(row['n'])==len(j)*(len(j)+1)//2
  for key,sign in [('low',-1.),('high',1.)]:
   z=sign*(A-(1+float(row[key])*1e-6)*target)
   err=abs(max(z[j]-np.minimum.accumulate(z[2000:])[:len(j)]))
   maxerr=max(err,maxerr)
   assert err<1e-7,(row,err)
  i,j=int(row['i']),int(row['j'])
  assert abs(((A[j]-A[i])/(S*(j-i))-1)*1e6-float(row['worst']))<1e-4
 print(out,len(rows),'rows verified, max prefix slack residual in time units',maxerr)
if __name__=='__main__':
 for k in sys.argv[1:]:check(int(k))
