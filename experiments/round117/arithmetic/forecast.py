from math import pi
from cmath import exp
import json
rows=json.load(open('results.json'))
for eps in [1,.5,.25,.125,.0625,.03125,0]:
 for d in [2,10]:
  k=.20890894205034952*eps**2
  w=k if d==2 else 1+.20890894205034952-k
  a=.5*.04**4*12**3*w**3*7/81/35.20998364864988**2
  v=[r for r in rows if r['g']==[9,80,1,d] and r['eps']==eps and r['target']!=None and r['b']!=0]
  if a:
   print(eps,d,'predicted',a,'minimum',min(abs(complex(*z)) for x in v for z in x['z'][2]),'max relative complex error',max(abs(complex(*z)/(-a*exp(1j*sgn*d*x['target']*2*pi/9))-1) for x in v for sgn,z in zip([-1,1],x['z'][2])))
