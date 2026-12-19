import numpy as np
from pathlib import Path
import re
from math import prod,pi
from scipy.integrate import dblquad
def face(k):return dblquad(lambda y,x:(1+x*x+y*y)**(-k),-1,1,lambda x:-1,lambda x:1,epsabs=2e-13,epsrel=2e-13)[0]
f1=6*face(2)/(4*pi);f2=6*face(2.5)/(4*pi)
w={abs(1-5*j):prod((.2-k)/(j-k) for k in range(-3,4) if j!=k)/8 for j in range(-3,4)}
w[5]=4/75;w[10]=-1/300
coef=sum(c*j*(j*j-1) for j,c in w.items())
print('mean max, mean square, face3, stencil',f1,f2,face(3),coef)
D=[]
for p in sorted(Path('.').glob('seedE*.txt')):
 R,N=map(int,re.findall(r'\d+',p.stem))
 H=N/2;z=np.loadtxt(p);m,A,B=np.fromfile('profile%d.bin'%R,count=3)
 alpha=m*A/(4*pi);J=z[33]+2*z[34]
 raw=(m*J-z[11])*B/A
 first=2*pi*alpha**2*f1/H*B/A
 second=-2*pi*alpha**3*f2/H**2*B/A
 edge=coef*face(3)*alpha**2/H**2*B/A
 D.append([R,N,raw,raw-first,raw-first-second,raw-first-second-edge])
a=np.array(sorted(D))
for R in np.unique(a[:,0]):
 rows=a[a[:,0]==R]
 if len(rows)>1:
  print('R',R,'spans',np.ptp(rows[:,2:],axis=0),'predicted/measured residual',(np.ptp(rows[:,3]-rows[:,5]))/np.ptp(rows[:,3]))
large=np.array([a[a[:,0]==r][-1] for r in np.unique(a[:,0])])
for low in [24,28,32,36,40]:
 b=large[large[:,0]>=low]
 print('extrapolate',low,np.polyfit(1/b[:,0]**2,b[:,2:],1)[1])
np.savetxt('all.txt',a)
