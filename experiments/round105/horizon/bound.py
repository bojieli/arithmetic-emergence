"""Exact rational majorant for periodic images of the finite input plates."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json

def exp_bounds(x):
 # For positive x below 5, from order 31 onward each ratio is <= 5/32.
 assert 0<x<5
 lower=sum(x**i/factorial(i) for i in range(31))
 return lower,lower+x**31/factorial(31)/(1-F(5,32))
def validate():
 for lo,hi,ll,lu,small in [('33.20','37.21','3.50','3.62',True),('82.79','86.80','4.41','4.47',False)]:
  lo,hi,ll,lu=map(F,(lo,hi,ll,lu))
  assert exp_bounds(ll)[1]<lo and exp_bounds(lu)[0]>hi
  assert -12<hi*(ll/5-1)-F(4,175) and lo*(lu/5-1)<-8
  e=F(4,175) if small else 0
  assert -1<ll/5-F(4,5)-e and lu/5-F(4,5)+e<F(1,10)
 assert 4/(F('82.79')-F('37.21'))<F(1,10) and 24/(2*F('33.20'))<1
 h2=F('.19671567867310397')**2
 assert 0<2-F('8.5')*h2<2-F('2.4')*h2<F(7632,4000)
 assert h2<F(156,4000)
def bounds():
 validate()
 K={0:1};P={}
 tail=[F(0)]
 out=[F(0)]
 for t in range(1,233):
  g=K.get
  K,P={i:7632*g(i,0)+16000000*P.get(i,0)+156*(g(i-5,0)+g(i+5,0))+39*(g(i-1,0)+g(i+1,0)) for i in range(-5*t,5*t+1)},K
  tail.append(F(sum(v for i,v in K.items() if i>=620),4000**t))
  eps=6*(tail[t]/20+(4*tail[t-2]/5 if t>=2 else 0))
  assert out[-1]<=eps<F('7.09e-72')
  out.append(eps)
 return out
if __name__=='__main__':
 out=bounds()
 print('maximum upper bound',float(out[-1]))
 Path('bound.json').write_text(json.dumps([float(v) for v in out],indent=1))
