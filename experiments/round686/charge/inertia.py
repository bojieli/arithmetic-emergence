from measure import parts
from scipy.integrate import quad
import numpy as np
k=quad(lambda u:630*u**4*(1-u)**4/(80+80*u),0,1)[0]/(8*np.pi)
for name in ('main','bare'):
 p=parts(np.loadtxt('../../round682/charge/'+name+'.txt'))
 E=p[0]
 q=(1-np.sqrt(1-4*k*E))/(2*k)
 M=E+k*q*q/3
 print(name,'E, model q, model I, apparent q/I-1 ppm',E,q,M,1e6*(q/M-1))
# Check the local boost formula on an exact scalar wave X=1+epsilon cos(k z−k t)
# homogeneous transverse in a finite weighted ball, arbitrary transverse aperture
x,w=np.polynomial.legendre.leggauss(96)
r=40*(x+3)
Rw=40*w
u=x
k0=.057
amp=.08
chi=lambda a:a**5*(126+a*(-420+a*(540+a*(-315+70*a))))
ri=np.r_[40*(x+1),r]
wi=np.r_[40*w,40*w*chi((160-r)/80)]
shell=Rw*630/80*((160-r)/80)**4*((r-80)/80)**4
def integral(rr,wr,g):
 return 2*np.pi*(wr*rr**2)@(g(rr[:,None],u[None,:])@w)
def density(z):return (amp*k0*np.sin(k0*z+.123))**2
def boosted(v):
 scale=np.sqrt((1+v)/(1-v))
 return integral(ri,wi,lambda r,u:scale**2*density(scale*r*u))
E=integral(ri,wi,lambda r,u:density(r*u))
H=integral(r,shell,lambda r,u:r*u**2*density(r*u))
print('plane wave E H predicted',E,H,E+H)
for step in [.01,.001,.0001,.00001]:
 ans=(boosted(step)-boosted(-step))/(2*step)
 print(step,ans,'relative difference',ans/(E+H)-1)
