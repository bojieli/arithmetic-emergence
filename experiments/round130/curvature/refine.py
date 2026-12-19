from math import pi,log,acos,sin,cos,sqrt
from statistics import fmean
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import design,K,e,fp
h=.2;C=12*(1+K)
soft=[v/fmean(e) for v in e]
def transfer(l):
 u,t,v,w=1.,0.,0.,1.
 du,dt,dv,dw=0.,0.,0.,0.
 for k in range(4):
  g=2+h*h*(fp(k)-l)
  du,dt,dv,dw=g*du-dv-h*h*u,g*dt-dw-h*h*t,du,dt
  u,t,v,w=g*u-v,g*t-w,u,t
 return u,t,w,du+dw
def temporal(l):
 u,t,w,deriv=transfer(l)
 theta=acos((u+w)/2) if l else 0.
 re=(cos(theta)-u)/t
 I=-sin(theta)/t
 a=1.;prev=complex(re,I)
 vals=[]
 for i in range(4):
  vals.append(abs(a)**2)
  a,prev=(2+h*h*(fp(i)-l))*a-prev,a
 moment=h*h*fmean(vals)*fmean(v*x for v,x in zip(vals,soft))
 return theta,moment/(I*I if l else -deriv/t**2),I
upper_theta,high_factor,_=temporal(C)
_,low_factor,_=temporal(0.)
out={}
for r in (1,2):
 l0=design(r,False)[0]
 vals=[]
 for k in range(11):
  eps=2.**(-k)
  l=l0*eps**2
  th1,f1,i1=temporal(l)
  th2,f2,i2=temporal(C-l)
  mu0=9.6*K-.6*l0
  vals.append(dict(epsilon=eps,lower_frequency=th1/(4*h*eps),upper_frequency=th2/(4*h*eps),
     signature_lower=i1,signature_upper=i2,lower=f1*l,upper_full=-f2*(C-l),upper_blend=-f2*mu0*eps**2,
     relative_errors=dict(lower=f1*l/low_factor-1,upper_full=f2*(C-l)/(high_factor*C)-1,upper_blend=f2/high_factor-1)))
 out[r]=dict(limit_lower=low_factor,limit_upper_full=-high_factor*C,
   limit_upper_blend_over_eps2=-high_factor*mu0,limit_eps_omega=upper_theta/(4*h),records=vals)
 print(r,low_factor,-high_factor*C,-high_factor*mu0,upper_theta/(4*h))
 for i in [0,1,-1]:print(vals[i])
Path('refinement.json').write_text(json.dumps(out,indent=1))
