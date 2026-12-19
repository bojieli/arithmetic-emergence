import math,subprocess,concurrent.futures
from math import *
def calc(z):
 n,d,b,t,theta=z
 r=subprocess.check_output(['./leak',*map(str,[n,0,b,d,t,theta])],text=True).split()
 assert abs(float(r[6]))<1e-11
 return float(r[5])
ns=(5,7,9,11)
A=.009208151015845567
def ps(n):
 k=n//2
 return sorted({1,1.5,(k+1)/2,k-.25,k,k+.5,99})
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 cases=[(n,d,p,t) for n in ns for p in ps(n) for t in [.05,.025] for d in ([64,256,1024,4096,16384] if t==.05 else [4096,16384])]
 jobs=[(n,d,(A/d)**(p-1) if p!=99 else 0,t,0) for n,d,p,t in cases]
 with open('slope.log','w') as f:
  for row,x in zip(cases,pool.map(calc,jobs)):print(*row,x,file=f,flush=True)
 # λ1 and λK contribute (1/2 + r) to the cubic vertex.
 base=[(n,d,0,.05,0) for n in ns for d in [1,16]]
 jobs=[];rows=[]
 for (n,d,*_),x in zip(base,pool.map(calc,base)):
  u=sin(pi*(n//2)/n)/sin(pi/n)
  c=n*(.5+u*u)*(2/3)**1.5/(1+2*u)
  scale=sqrt(x/(c*A/d))
  for h in [.01,.1,1,10,100]:
   for phase in [0,pi/4,pi/2]:
    jobs.append((n,d,h*scale,.05,phase));rows.append((n,d,x,scale,h,phase))
 with open('cross.log','w') as f:
  for row,y in zip(rows,pool.map(calc,jobs)):print(*row,y,y/row[2],file=f,flush=True)
