from math import *
from pathlib import Path
import json,sys
K=.20890894205034952
A,B=84.79318771573914,35.209983648649875
fp=lambda k:-.8+.2*log((A,B,B,A)[k%4])
e=[1,1+.04*fp(0),1+.04*fp(0),1]
amp=json.loads(Path('matching.json').read_text())['amplitude'] if Path('matching.json').exists() else None
cases={'check700':(700,10.,320,1,.075,1),'pilot':(820,24.,8,1,.075,1),
 'matched1300':(1300,24.,600,1,amp,1),'matched1360':(1360,24.,600,1,amp,1),'fixed1300':(1300,24.,600,1,.075,1)}
def design(high,p=0):
 a=[1.]*5
 for _ in range(400):
  b=[a[(j+1)%5]+a[(j-1)%5]+(4+2*cos(2*pi*j/5))*a[j] for j in range(5)]
  a=[v/b[0] for v in b]
 l=K*(8-b[0])+4*K*sin(.1*p)**2+4*sin(.5*p)**2
 if high:l=12*(1+K)-l
 u,t,v,w=1,0,0,1
 for k in range(4):
  g=2+.04*(fp(k)-l)
  u,t,v,w=g*u-v,g*t-w,u,t
 theta=acos((u+w)/2)
 return [theta/.8,(cos(theta)-u)/t,-sin(theta)/t]+a
def curvature(high):return 2*(design(high,1e-4)[0]-design(high)[0])/1e-8
if __name__=='__main__':
 n,s,T,r,amp,taper=cases[sys.argv[1]]
 assert amp is not None
 print(n)
 print(r,T,taper,120 if s==10 else 280,amp,s,*design(r<0)[1:])
