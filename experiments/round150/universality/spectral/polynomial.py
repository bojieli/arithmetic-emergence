from math import cos,sin,pi,acos
from cmath import exp
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path('../../../round119/delayed').resolve()))
from cases import K,fp
C=12*(1+K);center=C/2;span=center-.16
def R(x):
 l=center+span*x
 u,t,v,w=1.,0.,0.,1.
 for k in range(4):
  g=2+.04*(fp(k)-l)
  u,t,v,w=g*u-v,g*t-w,u,t
 theta=acos((u+w)/2)
 return (exp(-1j*theta)-u)/t
def fit(n):
 angles=[pi*(j+.5)/(4*n) for j in range(4*n)]
 data=[R(cos(t)) for t in angles]
 return [sum(a*cos(i*t) for a,t in zip(data,angles))/(len(angles) if i==0 else len(angles)/2) for i in range(n+1)]
def error(coeff,x):
 a=b=0j
 for v in coeff[:0:-1]:a,b=2*x*a-b+v,a
 return abs(x*a-b+coeff[0]-R(x))
if __name__=='__main__':
 out={}
 for n in (64,96,128):
  coeff=fit(n)
  worst=max(error(coeff,cos(pi*k/10000)) for k in range(10001))
  print(n,worst)
  out[n]=worst
 assert out[128]<1e-7
 Path('coeff.inc').write_text(f'constexpr int degree={n};\nconstexpr double mid={center:.17g},span={span:.17g};\n__device__ __constant__ double2 coeff[degree+1]={{\n'+',\n'.join('{%.17g,%.17g}'%(q.real,q.imag) for q in coeff)+'\n};\n')
 Path('fit.json').write_text(json.dumps(out,indent=1))
