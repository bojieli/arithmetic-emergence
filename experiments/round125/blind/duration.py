"""Independent spatial spectra and exact-period values of a decimated local wave."""
import sys,math,json
from pathlib import Path
from functools import lru_cache
from math import pi,sin,cos,sqrt,asin,fsum,floor,log2
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round123'/'selection'))
from modes import solve_cell
from returns import measured,wave
K0=.20890894205034952
eta=1.003521721648241
M=2+eta+1/eta
s=35
@lru_cache(None)
def spectrum(d):
 # Use all counter harmonics. Y frequencies differing by 2*pi/n repeat.
 vals=[]
 for r in range(d):
  g=math.gcd(d,r)
  n=d//g
  for nx in range(s//n):
   for ny in range(s//n):
    t=solve_cell(n,r//g,[(1,1)],2*pi*nx/s,2*pi*ny/s,False)[0]
    for z in t:
     for w in range(s):
      vals.append((n,z+4*sin(pi*w/s)**2))
 assert sum(n for n,l in vals)==d*s**3
 return vals
def M00(t):
 # Transfer of (1,0) through a complete four-tick coefficient cycle.
 x=1+eta-t
 y=1+1/eta-t
 return x*(y*(y*x-1)-x)-(y*x-1)
def evolved(l,e):
 if l==0:return e+10*(M00(0)-1)
 if e==0:
  angle=.8*sqrt(2*.04*M*(M-2)/.64*K0*l)
  return (M00(0)-1)*sin(10*angle)/angle
 t=.04*K0*e*e*l
 u=.5*t*(M-2-t)*(2*M-(M+2)*t+t*t)
 angle=2*asin(sqrt(u/2))
 a=10*angle/e
 return e*(cos(a)+(M00(t)-cos(angle))*sin(a)/sin(angle))
def ret(d,e):
 vals=spectrum(d)
 return fsum(n*evolved(l,e) for n,l in vals)/(d*s**3)
def main():
 ref=[float(wave(measured(d,s,1,40),0)[40]) for d in (5,7)]
 rows=[]
 for e in [2**-j for j in range(13)]+[0.]:
  x,y=ret(5,e),ret(7,e)
  gap=abs(x-y)
  bits=floor(-log2(gap/2))+1
  rows.append(dict(e=e,T=8,ticks=round(40/e) if e else None,d5=x,d7=y,gap=gap,bits=bits))
  print(e,gap,bits)
 err=max(abs(a-rows[0][b]) for a,b in zip(ref,['d5','d7']))
 print('independent',err,rows[-1])
 assert err<1e-12
 Path('duration.json').write_text(json.dumps(dict(check=err,rows=rows),indent=1)+'\n')
if __name__=='__main__':main()
