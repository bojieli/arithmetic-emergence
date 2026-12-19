import numpy as np
def lap(x,h):return (np.roll(x,1)+np.roll(x,-1)-2*x)/h**2
def div(a,x,h):
 flux=(a+np.roll(a,-1))*.5*(np.roll(x,-1)-x)/h
 return (flux-np.roll(flux,1))/h
def check(L,p,q):
 h=2*np.pi/L
 x=np.arange(L)*h
 r=1.08-.08*np.cos(x)
 # r_t(0)=0, r(0)=1 and r_xx(0)=.08
 rt=.09*np.sin(x)
 chi=1+.25*np.sin(x)+.13*(1-np.cos(3*x))
 ct=.07*np.cos(x)
 f=r**p;N=r**q
 a=N**2/f**3
 def accel(u,P):
  F=u**P
  return div(F**2,u,h)-P*F**2/u*((u-np.roll(u,1))**2+(u-np.roll(u,-1))**2)/(2*h*h)
 rtt=accel(r,p)
 # Differentiate the actual radial evolution independently of metric equation
 eps=1e-4
 def fd(e):return (accel(r+e*chi,p)-accel(r-e*chi,p))/(2*e)
 ctt=(4*fd(eps/2)-fd(eps))/3
 # y=w chi in covariant scalar action
 m=1.5*p-q
 w=r**m
 wt=m*w/r*rt
 wtt=m*w/r*rtt+m*(m-1)*w/r**2*rt**2
 y=w*chi
 yt=wt*chi+w*ct
 ytt=wtt*chi+2*wt*ct+w*ctt
 at=-2*m*a*rt/r
 res=w*(a*ytt+at*yt-div(a*f*f,y,h))
 # analytic metric residual on on-shell radial perturbation
 rx=.08*np.sin(x)
 pred=chi*(2*p*r**(2*p-1)*.08*np.cos(x)+p*(2*p-1)*r**(2*p-2)*rx**2
           -m*(m+1)*rt**2/r**2 + m*(m+1-p)*r**(2*p-2)*rx**2)
 assert abs(res[0]-2*p*.08)<40*h*h
 return res[0],max(abs(res-pred))
for p,q in [(0,1),(0,0),(2,1),(2,3),(-1,.5),(1,1.5)]:
 print('p,q',p,q)
 for L in [64,128,256,512]:
  print(L,*check(L,p,q))
