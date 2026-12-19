"""First-order Gaussian probe response to a slowly varying scalar potential."""
from math import exp,cos,sin,pi,sqrt
from statistics import fmean
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import strength,a0,design,K
m=design(2,False)[1]
c2=.04*(25+K)
J=strength(a0)
def j0(x):return sin(x)/x
def j1(x):return (sin(x)/x-cos(x))/x
def free(w,t):
 return cos(w*t)-1j*m*sin(w*t)/w
def Dw(w,t):
 return -t*sin(w*t)-1j*m*(t*cos(w*t)/w-sin(w*t)/w**2)
def predict(s,t,num=100):
 p=[(i+.5)*8/(num*s) for i in range(num)]
 F=[];V=[];M=0j;D=0j;B=0j;C=0j
 for x in p:
  a=m*m+c2*x*x
  w=sqrt(a)
  f=x*x*exp(-.5*(s*x)**2)
  h=free(w,t)
  v=0j
  for k in range(num):
   u=(k+.5)*t/num
   v+=2*sin(w*(t-u))/w*((c2-a*s*s)*free(w,u)+w*c2*Dw(w,u))
  v*=t/num
  F.append(f*h)
  V.append(-x*f*v)
  aperture=3*j1(x)/x
  M+=f*h*aperture
  D-=f*w*Dw(w,t)*aperture
  B+=f*h*aperture*j0(2*x)
  C-=x*f*v*aperture*j1(2*x)
 den=moment=0.
 for k in range(num):
  r=(k+.5)*15/num
  h=sum(h*j0(x*r) for x,h in zip(p,F))
  v=sum(v*j1(x*r) for x,v in zip(p,V))
  den+=r*r*abs(h)**2
  moment+=r**3*(h.conjugate()*v).real
 # Output signs correspond to a source at smaller W.
 return dict(phase=-(D/M).imag,slope=(C/B).imag*.5,centroid=-(2/3)*moment/den)
def mean(s,num=100):
 signal=[predict(s,.2*k,num) for k in range(33,41)]
 return {k:fmean(q[k] for q in signal) for k in signal[0]}
def scaled(result,d):
 g=.001*J/(4*pi*c2*d)
 return {k:v*g/(1 if k=='phase' else d) for k,v in result.items()}
if __name__=='__main__':
 rows={}
 for s in (3,4,5,6,7.5,10):
  a=mean(s);b=mean(s,200)
  rows[s]=dict(coefficients=b,at48=scaled(b,48),at40=scaled(b,40),quadrature={k:abs(a[k]/b[k]-1) for k in a})
  print(s,rows[s],flush=True)
 Path('predictions.json').write_text(json.dumps(rows,indent=1))
