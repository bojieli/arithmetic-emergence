import numpy as np
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round1188/front'))
from bands import mus,B,c,peak
mu=mus[-1];r=.1;s=.5
k0,v0=peak(r,mu*s*s,1)
g=np.expm1(1j*k0)
L=np.array([[c*g,0],[np.sqrt(mu)*s*g,r]])
val,V=np.linalg.eigh(L.conj().T@L)
om=np.sqrt(val[1])
# Unscaled spatial lattice in [-3n,3n], zero-boundary ghost u.
def test(n,W,step):
 h=.2/n;j=np.arange(-3*n,3*n+1);x=h*j
 freq=2*c*np.sin(h/2)
 def coeff(t):
    phase=x-freq*t
    return (1+.5*np.sin(phase))**2*h*h*mu, np.sqrt(mu)*np.sin(h/2)/h*np.cos(phase+.5*h)
 def terms(t,Y):
    u,y=Y[:2]
    m,b=coeff(t)
    d=np.roll(u,-1)-u;d[-1]=-u[-1]
    z=r*y+b*d
    return m,b,d,z
 def rhs(t,Y):
    m,b,d,z=terms(t,Y)
    stress=B*d+b*z
    force=stress-np.roll(stress,1)-m*Y[0]
    force[0]+=stress[-1]-B*Y[0,0]
    return np.array([Y[2],Y[3],force,-r*z])
 def energy(t,Y):
    m,b,d,z=terms(t,Y)
    e=Y[2]**2+Y[3]**2+B*d*d+z*z
    return e+m*Y[0]**2,e+h*h*Y[0]**2
 wave=np.exp(1j*k0*j)*np.cos(np.pi*np.clip(j/W,-1,1)/2)**2*(abs(j)<W)
 phase=V[:,1,None]*wave[None,:]
 Y=np.vstack([phase,-1j*om*phase]).real
 E0,A0=energy(0,Y)
 cx0=E0@j/E0.sum()
 # Richardson-corrected classic RK4
 def rk(t,Z,dt):
    a=rhs(t,Z)
    b=rhs(t+.5*dt,Z+.5*dt*a)
    d=rhs(t+.5*dt,Z+.5*dt*b)
    f=rhs(t+dt,Z+dt*d)
    return Z+dt/6*(a+2*b+2*d+f)
 for i in range(round(n/step)):
    t=i*step
    lo=rk(t,Y,step)
    hi=rk(t+step/2,rk(t,Y,step/2),step/2)
    Y=hi+(hi-lo)/15
 E,A=energy(n,Y)
 return np.array([(E@j/E.sum()-cx0)/n,E[j>W+(c+.015)*n].sum()/E.sum(),E.sum()/E0.sum()-1,A.sum()/A0.sum()-1,E[abs(j)>2.5*n].sum()/E.sum()])
print('k,v0,c',k0,v0,c)
print('n width step speed exterior energyDelta augmentedDelta outer')
for n,W,dt in [(256,48,.5),(512,48,.5),(1024,48,.5),(2048,48,.5),(2048,48,.25),(2048,80,.5)]:
 ans=test(n,W,dt)
 print(n,W,dt,*[f'{x:.10g}' for x in ans],flush=True)
