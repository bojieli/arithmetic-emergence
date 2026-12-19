from math import *
from cmath import exp
from itertools import permutations,product
import json
from pathlib import Path
K=.20890894205034987;H=1.;r=.41524542946407314
eta=r+.04*(12*(1+K)+.2);a,b=1+eta,1+1/eta
h=.2;k0=pi/10
def axial(x):return 4*K*sin(x/2)**2+4*H*sin(2.5*x)**2
def J(x):return K*sin(x)+5*H*sin(5*x)
def phase(l):
 u=.04*l;A=a-u;B=b-u
 return 2*asin(.5*sqrt(u*(a+b-2-u)*(A+B+A*B)))
def floquet(l):
 x,y=a-.04*l,b-.04*l;z=(x,y,y,x)
 def end(u,v):
  for c in z[1:]:u,v=v,c*v-u
  return v
 th=phase(l)
 t=(exp(-1j*th)-end(1.,0.))/end(0.,1.);s=-t.imag/h
 u=[1,t,y*t-1,y*(y*t-1)-t]
 assert s>0
 g=[v*exp(.25j*th*n)for n,v in enumerate(u)]
 return z,u,g,s
def root(f,l,h):
 assert f(l)<0<f(h)
 for i in range(70):
  m=(l+h)/2
  if f(m)>0:h=m
  else:l=m
 return (l+h)/2
def fold(x):return abs(remainder(x,tau))
def L(P):return sum(map(axial,P))
def vertex(P):return (J(P[0])**2-J(P[1])**2,2*J(P[0])*J(P[1]))
def target(k):return phase(axial(k))
def tune():
 t=root(lambda x:phase(x+axial(pi))+phase(x+axial(k0-pi))+target(k0)-tau,0,2*axial(pi))
 x=root(lambda x:axial(x)+axial(pi)-t,0,pi/5)
 y=root(lambda y:2*axial(y)-t,0,pi/5)
 P=[x,pi,pi];Q=[y,y,pi];ratio=abs(vertex(P)[0]/vertex(Q)[1])
 return [(P,.001),(Q,.001*ratio)]
def line(P,A,k=k0):
 # positive temporal signal at +k comes from the conjugate pump at -P
 Q=[P[0],P[1],P[2]+k];l,m=L(P),L(Q)
 S=phase(l)+phase(m)
 u,v=vertex(P);z,p,g,s=floquet(l);z2,q,g2,s2=floquet(m)
 weights=[(2*A*f)**2/(2*s2) for f in (u,v)]
 c=[sum(g[n]*g2[n]*exp(-.5j*pi*n*j)for n in range(4))/4 for j in range(4)]
 return dict(P=P,A=A,phase_p=phase(l),phase_q=phase(m),target=target(k),folded=fold(S),detuning=fold(S)-target(k),beat=abs(phase(l)-phase(m)),vertex=[u,v],weights=weights,raw_factors=[abs(x)**2 for x in c],signed_raw=-sum(weights)*abs(c[1])**2)
pumps=tune()
if __name__=='__main__':
 data=[line(*x) for x in pumps]
 def deriv(f,d):return (f(k0-2*d)-8*f(k0-d)+8*f(k0+d)-f(k0+2*d))/(12*d)
 slopes=[[deriv(target,d),deriv(lambda k:line(*pumps[0],k)['folded'],d)]for d in [1e-4,5e-5]]
 Path('tuned.json').write_text(json.dumps(dict(data=data,slopes=slopes),indent=1))
 with open('continuation.txt','w')as f:
  print('k_over_k0 target folded beat error',file=f)
  for x in [.01,.1,.25,.5,.75,.9,.99,1,1.01,1.1,1.25,1.5,2]:
   y=line(*pumps[0],x*k0)
   print(x,*[y[k] for k in ['target','folded','beat','detuning']],file=f)
 with open('volume.txt','w')as f:
  print('L pump phase_err err_x_L strength plus_fraction wide narrow wide_fixed_total',file=f)
  for n in [40,80,160,320,640,1280,2560,5120]:
   for i,(P,A) in enumerate(pumps):
    rounded=[round(v*n/tau)*tau/n for v in P]
    y=line(rounded,A)
    diff=y['detuning'];w=sum(y['weights'])
    wide=w if abs(diff)<tau/n else 0
    narrow=w if abs(diff)<1/n**2 else 0
    print(n,i,diff,diff*n,w,y['weights'][0]/w if w else 0,wide,narrow,wide*(40/n)**3,file=f)
 with open('directions.txt','w')as f:
  print('pump observable_axis nearest_gap sum_gap beat_gap',file=f)
  for i,(P,A) in enumerate(pumps):
   for j in range(3):
    U=P.copy();U[j],U[2]=U[2],U[j]
    gap=[[abs(y['detuning']),abs(y['beat']-target(k0))]for y in [line(U,A,k0),line(U,A,-k0)]]
    print(i,j,min(map(min,gap)),*map(min,zip(*gap)),file=f)
