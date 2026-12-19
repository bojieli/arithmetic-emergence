from pathlib import Path
import math,sys,json
sys.path.insert(0,str(Path('../motion').resolve()))
import os
base=Path.cwd()
os.chdir("../motion")
from forecast import *
os.chdir(base)
def response(d,N=240,limit=14,taper=True):
 k=K/d**2;H=1+K-k;c2=.04*(k+25*H)
 l0=design(1,False)[0]/d**2
 re,im,_=wave(0,d,1,False)
 y0=complex(re,im)
 y,yminus=1.,y0
 den=0.
 for t in range(4):
  den+=e[t]*abs(y)**2*l0
  y,yminus=(2+.04*(fp(t)-l0))*y-yminus,y
 n=340*d
 a=[0.]*n
 g=[2+.04*fp(t) for t in range(n)]
 radii=[(j+.5)*3/N for j in range(N)]
 w=[x*exp(-.5*x*x)*(1 if x<=2.5 else .5+.5*cos(2*pi*(x-2.5))) for x in radii]
 for j in range(N):
  z=(j+.5)*limit/N
  f=sqrt(2/pi)*3/N*sum(q*sin(z*x)/z for q,x in zip(w,radii)) if taper else exp(-.5*z*z)
  p=z/12
  l=l0+c2*p*p/d**2
  mu=l0+4*k*.04*p*p/d**2
  factor=4/sqrt(pi)*limit/N*z*z*f*f*mu/den
  y,yminus=1.,y0
  for t in range(n):
   a[t]+=factor*e[t%4]*abs(y)**2
   y,yminus=(g[t]-.04*l)*y-yminus,y
 return [sum(a[i:i+4]) for i in range(0,n,4)]
if __name__=='__main__':
 out={}
 for d in (1,2):
  out[d]=dict(taper=response(d),gaussian=response(d,taper=False),fine=response(d,480),cutoff=response(d,360,21))
  print(d,{k:sum(q[:70*d])/(70*d) for k,q in out[d].items()})
 Path('targets.json').write_text(json.dumps(out,indent=1))
