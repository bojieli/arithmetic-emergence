from symbol import *
from math import exp,atan2
import json
from pathlib import Path
def ray(d,p,A,b,law,n=240,y0=1):
 # x and y in units of Gaussian length R. Hamiltonian is the exact
 # local Bloch frequency. Integrate both momenta and the transverse position.
 def flow(x,r):
  y,u,w=r
  F=A*exp(-.5*(x*x+y*y))
  om,vx,vy,j=dispersion(d,'light',u,F,b,law,w)
  assert vx>0
  return (vy/vx,x*F*j/vx,y*F*j/vx)
 def advance(r,a,k):return tuple(x+a*j for x,j in zip(r,k))
 h=16/n;r=(y0,p,0.)
 om0=dispersion(d,'light',p,0,b,law)[0]
 drift=0
 for i in range(n):
  x=-8+i*h
  k1=flow(x,r);k2=flow(x+h/2,advance(r,h/2,k1))
  k3=flow(x+h/2,advance(r,h/2,k2));k4=flow(x+h,advance(r,h,k3))
  r=advance(r,h/6,[j+2*k+2*l+m for j,k,l,m in zip(k1,k2,k3,k4)])
  if i%(n//16)==0:
   f=A*exp(-.5*((x+h)**2+r[0]**2))
   drift=max(drift,abs(dispersion(d,'light',r[1],f,b,law,r[2])[0]/om0-1))
 y,u,w=r
 om,vx,vy,j=dispersion(d,'light',u,0,b,law,w)
 return atan2(vy,vx),atan2(w,u),max(drift,abs(om/om0-1))
def calc(d,p,A,b,law):
 om,vx,_,j=dispersion(d,'light',p,0,b,law)
 # ratio of transverse curvature times momentum to group velocity
 lx=wave(d,p)[1]
 bend=2*c(d)**2*p/(free*lx*d*d)
 coeff=j*bend/(p*vx)
 gauss=sqrt(2*pi)*exp(-.5)
 n=960 if d<=2 and A==.1 else 240
 k=ray(d,p,A,b,law,n)
 r=ray(d,p,A,b,law,n//2)
 rev=ray(d,p,A,b,law,n,-1)
 held=dispersion(d,'light',p,A,b,law)
 K,H=W(d)
 delta=p*1e-4
 def deriv(q):return dispersion(d,"light",q,0,b,law)[3]
 gd=(8*(deriv(p+delta)-deriv(p-delta))-deriv(p+2*delta)+deriv(p-2*delta))/(12*delta*vx)
 return dict(d=d,p=p,A=A,b=b,law=law,theta=k[0],moment_angle=k[1],drift=k[2],step_error=abs(k[0]-r[0]),reversal=abs(k[0]+rev[0]),linear=gauss*A*coeff,monopole_per_A=2*coeff,long_ratio=4*K/(K+25*H) if law=='blend'else 1,linear_ratio=-coeff/(gamma*R0),omega_fractional_shift=held[0]/om-1,group_fractional_shift=held[1]/vx-1,group_derivative=gd)
out=[calc(d,p,A,b,law)for d in [1,2,4,8,16,32,64,128,256,1024]for p in [.1,.3,.6,1.]for A in [1e-6,.001,.01,.03,.1]for b in [0,1]for law in ['blend','full']]
Path('rays.json').write_text(json.dumps(out,separators=(',',':')))
for k in ['step_error','reversal','drift']:print(k,max(t[k]for t in out))
for t in out:
 if t['d']in [1,8,32,256] and t['b']==1 and t['p']in[.1,1] and t['A'] in [.01,.03] and t['law']=='blend':print(t['d'],t['p'],t['A'],t['long_ratio'],t['linear_ratio'],t['linear'],t['theta'],t['group_fractional_shift'])
