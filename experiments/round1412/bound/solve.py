from pathlib import Path
import numpy as np,csv
from scipy.linalg import eigh_tridiagonal
from scipy.interpolate import CubicSpline
src=Path('../../round1383/reversal')
s=1.25
r,U,A,C=np.loadtxt(src/'profile.txt').T
pot=CubicSpline(s*r,U/s**2)
rows=[]
for i,(m,w) in enumerate(zip([.4156269377774534,.3594356706798569],np.loadtxt(src/'params.txt')[:2])):
 target=np.sqrt(m*m-(m*m-w*w)/s**2)
 for h in [.125,.0625]:
  for R in [300,600]:
   x=np.arange(h,R,h)
   b=.95/h**2
   val,vec=eigh_tridiagonal(2*b+m*m*(1-2*pot(x)),np.full(len(x)-1,-b),select='i',select_range=(0,1))
   f,g=np.sqrt(val)
   assert f<g<m and abs(f-target)<1e-5
   def ratio(rad):
    j=round(rad/h)-1
    return vec[j,1]/vec[j,0]
   a=ratio(10)/ratio(1)
   c=ratio(10)/ratio(.5)
   gap=g-f
   row=dict(carrier=i,h=h,R=R,target=target,ground=f,excited=g,gap=gap,ratio=a,half=c,match=abs(gap-.0113128)<.001 and abs(a-.856537)<.05)
   rows.append(row)
   print(i,h,R,'ground error, gap, ratio, half, match',f-target,gap,a,c,row['match'])
 assert max(abs(rows[-1][k]-rows[-2][k]) for k in ['gap','ratio','half'])<1e-5
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
