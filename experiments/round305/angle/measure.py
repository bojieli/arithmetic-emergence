import sys
sys.path.insert(0,'../../round304/ward')
from experiment import *
def test(n,t):
 a=(.6*sin(t),0.,.6*cos(t));b=(0.,0.,.4)
 vs=(a,geometries[0][1],b,geometries[0][3])
 p=shell(n,0,a,1);k=shell(n,0,b,1);q=shell(n,0,vs[1],1)
 h=tt(skew(n,k),0)
 u=plus(p,k);z=den(n,0,u);w=contract(h,F(n,0,p,u,2))
 gap,err,rows=run(n,0,vs,(1,1,1),0)
 A,B,g=leg(n,0,p,q,k,h,2)
 return z,w,w/z,rows[-1][4],add(A,B)
if __name__=="__main__":
 for power in [0,.5,1,1.5]:
  for n in (4,8,16,32,64,128):
   t=.2/n**power
   z,w,v,r,R=test(n,t)
   Z,W,V,s,S=test(0,t)
   ax=den(n,0,plus(shell(n,0,(0.,0.,.6),1),shell(n,0,(0.,0.,.4),1)))
   print(power,n,'%.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g'%(z,ax*n*n,(w/W).real,(v/V).real,abs(v/V-1),Z/(Z+ax),r,normdiff(R,S)/size(S),s))
