from math import log,cos,sin,acos,pi
import sys
K=.20890894205034952
A,B=84.79318771573914,35.209983648649875
fp=lambda k:-.8+.2*log((A,B,B,A)[k%4])
e=[1,1+.04*fp(0),1+.04*fp(0),1]
# side, width, number of steps, harmonic, amplitude, truncation
cases={'reference':(30,.8,16,1,.075,0),'blank':(30,.8,16,1,0.,0),
       'near600':(600,2.,48,1,.075,1),'near700':(700,2.,48,1,.075,1),
       'wide700':(700,10.,320,1,.075,1),'wide800':(800,10.,320,1,.075,1),
       'second700':(700,10.,320,2,.075,1),'half700':(700,10.,320,1,.0375,1)}
def design(r):
 a=[1.]*5
 for _ in range(400):
  b=[a[(j+1)%5]+a[(j-1)%5]+(4+2*cos(2*pi*r*j/5))*a[j] for j in range(5)]
  a=[v/b[0] for v in b]
 l=K*(8-b[0])
 p,t,v,w=1,0,0,1
 for k in range(4):
  g=2+.04*(fp(k)-l)
  p,t,v,w=g*p-v,g*t-w,p,t
 theta=acos((p+w)/2)
 return [(cos(theta)-p)/t,-sin(theta)/t]+a
if __name__=='__main__':
 n,s,T,r,amp,taper=cases[sys.argv[1]]
 print(n)
 print(r,T,taper,20 if s==2 else 120,amp,s,*design(r))
