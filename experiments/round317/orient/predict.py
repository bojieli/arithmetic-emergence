from math import sqrt,cos,sin,pi
import sys,json,os
sys.path[:0]=['../../round316/stencil','../../round315/window']
import stencil
from cone import *
from verify_cone import hw
P=.7;K=.35;angle=.28;length0=15;window=19.2
dirs=[((0,.6,.8),(1.,0.,0.),(0.,.8,-.6)),((2/3,2/3,1/3),(2/3,-1/3,-2/3),(-1/3,2/3,-2/3))]
def sigma(d):return sum(x**4 for x in d)
def calibration(d):
 z=[]
 for n in (8,16):
  f=lambda x:freq(n,0,mul(d,x))/x
  z.append([f(.5),f(1.25)])
 return z
def extract(z):
 def fit(n,v):return n*n*(v[1]**2-v[0]**2)/(1.25**2-.5**2)
 return (4*fit(16,z[1])-fit(8,z[0]))/3
def predict(B):
 v=0j
 for x,r in quad(30):
  D=P*K*angle**2*x-B*((P+K)**4-(P+K)*(P**3+K**3))
  F=P**2*angle**2*x/sqrt(2)
  A=F/D*(1-hw(window*D/(2*(P+K))))
  for y,s in quad(18):
   phi=y*pi/4
   R=P*angle*sqrt(x)*length0/c
   v+=s*r*A*cos(2*phi)*(cos(R*cos(phi))-cos(R*sin(phi)))
 return v
if __name__=='__main__':
 z=calibration((0.,0.,1.));face=calibration((1/sqrt(2),1/sqrt(2),0.))
 j={'axis':z,'face':face,'pred':[]}
 for d,*_ in dirs:
  w=2*sigma(d)-1
  b=w*extract(z)+(1-w)*extract(face)
  v=predict(b)/predict(0.)
  j['pred'].append([b,v.real,v.imag,abs(v-1)])
 json.dump(j,sys.stdout,indent=1)
