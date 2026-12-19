import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
c=.712768189823743
amplitude=.0031655
T=720
t=np.arange(T+1,dtype=float)
S=Polynomial([0,0,0,10,-15,6])
U=S.integ();V=(S*S).integ()
profiles={'single':('round850/pulse','pulse','round852/reverse','reverse',1,[(300,1)]),
          'quarter':('round856/weak','negative','round856/weak','positive',.25,[(300,1)]),
          'opposed':('round873/symmetric','pair','round873/symmetric','inverse',1,[(300,1)]),
          'return':('round875/return','return','round875/return','inverse',1,[(180,1),(390,-1)])}
def terms(case,sign,u):
 size,pulses=profiles[case][-2:]
 f=0;B=0;Q=0
 for edge,d in pulses:
  a=-sign*amplitude*d*size
  r=np.clip((u-edge+30)/60,0,1)
  s=np.clip((u-edge-90)/60,0,1)
  plateau=np.clip(u-edge-30,0,60)
  f+=a*(S(r)-S(s))
  B+=a*(60*(U(r)+s-U(s))+plateau)
  Q+=a*a*.5*(60*(V(r)+s-2*U(s)+V(s))+plateau)
 return f,B,Q
def point(case,sign,t=t):
 u=t.copy()
 if case=='opposed':return np.zeros_like(t),terms(case,sign,t)[1],u
 for _ in range(4):
  f,B,Q=terms(case,sign,u)
  u-=(u+B+Q-t)/(1+f+.5*f*f)
 f,B,Q=terms(case,sign,u)
 assert np.max(abs(u+B+Q-t))<1e-10
 return -c*(B+Q),B+Q,u
def rate_signal(case,sign,t,x):
 return terms(case,sign,t+x/c)[0] if case!='opposed' else .5*(terms(case,sign,t+x/c)[0]+terms(case,sign,t-x/c)[0])
def imposed(case,sign,x,width=1):
 xs=x if width==1 else savgol_filter(x,width,3)
 z=CubicSpline(t,xs);tt=np.arange(16*T+1)/16
 b=rate_signal(case,sign,tt,z(tt))
 vel=z(tt,1)/c
 assert np.max(np.abs(vel))<1
 integ=lambda y:cumulative_simpson(y,x=tt,initial=0)[::16]
 field=integ(b)
 movement=integ((1+b)*(-vel**2/(1+np.sqrt(1-vel**2))))
 return field,movement
if __name__=='__main__':
 for case in profiles:
  print(case)
  for sign in [1,-1]:
   x,a,u=point(case,sign);f,k=imposed(case,sign,x)
   assert np.max(abs(a-f-k))<1e-7
   b,B,Q=terms(case,sign,t)
   print(sign,'age, x, max abs x',a[-1],x[-1],abs(x).max(),'path RMS numerical',np.mean((a-f-k)**2)**.5,'late sampling vs fixed, motion',f[-1]-B[-1],k[-1])
