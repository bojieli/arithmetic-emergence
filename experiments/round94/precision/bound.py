from math import pi,sqrt,cos,sin,log2,ceil
from statistics import fmean
from cmath import phase,exp
from pathlib import Path
from array import array
import json,sys
proj=fmean(abs(cos(2*pi*i/5)) for i in range(5))/2
def bounds(ar,values,a,b):
 z=fmean(v.real for v in [u*u for u in ar])+1j*fmean(v.imag for v in [u*u for u in ar])
 S=sqrt(fmean(abs(u)**2 for u in ar))
 radius=abs(z)
 if min(a,b)>=0:
  rot=z*exp(-4j*pi*a*b/5)
  margin=min(radius-(2.5e-7)**2,radius*sin(pi/5-abs(phase(rot))))
 else:margin=(2.5e-7)**2-radius
 assert margin>0
 D=margin/(sqrt(S*S+margin)+S)/proj
 lim=[]
 for low in (8,16):
  err=[];K=[]
  for j in (1,2,3):
   h=.2*sqrt(j)
   for i in range(1,121):
    r=h*i
    if low-1e-9<=r<=1.5*low+1e-9:
     k=(j-1)*122+i
     c=4*pi*1.01*r*r/(2*h)
     err.append((values[k-1]-values[k+1])*c-1)
     K.append(c)
  lim.append((.02-sqrt(fmean(v*v for v in err)))/sqrt(fmean(v*v for v in K)))
 return D,min(lim)
def score(rows):
 return {k:[min(f),8-log2(min(f))] for k,f in [('product',[a for q,a,b in rows if q]),('missing',[a for q,a,b in rows if not q]),('gradient',[b for q,a,b in rows if q])]}
