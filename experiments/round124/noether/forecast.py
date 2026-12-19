"""Linear-gradient Gaussian continuum prediction for a conserved-charge centroid."""
from pathlib import Path
import sys,json
from math import sqrt,exp,sin,cos,pi
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import design,a0,K,strength
m=design(2,False)[1]
c2=.04*(25+K)
def H(w,t):return cos(w*t)-1j*m*sin(w*t)/w
def Hw(w,t):return -t*sin(w*t)-1j*m*(t*cos(w*t)/w-sin(w*t)/w**2)
def Kp(s,w,t):return -s*s*H(w,t)+c2*Hw(w,t)/w
def result(s,t,n):
 den=v=x=0.
 for i in range(n):
  p=(i+.5)*7/(n*s);w=sqrt(m*m+c2*p*p);f=p*p*exp(-s*s*p*p)
  a=H(w,t);k=Kp(s,w,t)
  V=Vt=0j
  for l in range(n):
   u=(l+.5)*t/n
   force=2*(c2*H(w,u)+w*w*Kp(s,w,u))
   V+=t/n*sin(w*(t-u))/w*force
   Vt+=t/n*cos(w*(t-u))*force
  kt=-s*s*(-w*sin(w*t)-1j*m*cos(w*t))+c2*(-sin(w*t)-w*t*cos(w*t)+1j*m*t*sin(w*t))/w
  v+=f*p*p*(a.conjugate()*(k-V)).imag
  x-=f*p*p*(V.conjugate()*kt+k.conjugate()*Vt).imag
  den+=m*f
 return dict(velocity=2*c2*v/(3*den),position=x/(3*den))
def compute(s):
 coeff=result(s,8,320)
 low=result(s,8,160)
 before=result(s,8-.0001,320)
 after=result(s,8+.0001,320)
 derivative=(after['position']-before['position'])/.0002
 ratio=derivative/coeff['velocity']-1
 run=[result(s,k*.2,100) for k in range(41)]
 return dict(end=coeff,quench_ratio=coeff['velocity']/(8*c2),quadrature=max(abs(low[k]/coeff[k]-1) for k in coeff),
     derivative=ratio,track=run)
if __name__=='__main__':
 out={}
 for s in (3,5,7.5,10):
  out[s]=compute(s)
  print(s,{k:v for k,v in out[s].items() if k!='track'},flush=True)
 Path('forecast.json').write_text(json.dumps(out,indent=1))
