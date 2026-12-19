from config import *
from cases import e
from math import exp
def strength(d,a=.05,g=.032):
 _,_,_,_,cell=design(1,False);re,im,_=wave(0,d,1,False)
 lam=design(1,False)[0]/d**2
 now,prev=1.,complex(re,im);z=0.
 for j in range(4):
  z+=e[j]*abs(now)**2
  now,prev=(2+.04*(fp(j)-lam))*now-prev,now
 return g*lam*d*d*a*a*sum(x*x for x in cell)/5*pi**1.5*12**3*z/(2*sum(x*x for x in e))
def predict(d,r,pct,m):
 k=K/d**2;h=1+K-k;c2=.04*(k+25*h)
 dt=.2/d
 delta=.032*strength(d)/(4*pi*c2*30)
 eta=-delta/30
 high=pct==99
 start=launches[f'{d}/{r}/{pct}']
 p0=start['p'];initial=complex(start['re'],start['im'])
 base=design(r,False)[0]/d**2
 vac0=12*(1+K)-base if high else base
 bond0=9.6*k-.6*base if high else base
 sign=-1 if high else 1
 norm=0;u=[0.]*(40*d+1)
 prop=[2+.04*fp(j) for j in range(len(u))]
 for i in range(2*m):
  z=p0+1.4*((i+.5)/m-1)
  vac=vac0+sign*(4*k*sin(.5*dt*z)**2+4*h*sin(2.5*dt*z)**2)
  L=sign*2*dt*(k*sin(dt*z)+5*h*sin(5*dt*z))
  bond=bond0+4*k*(sign*.8*sin(.5*dt*z)**2+.2*sin(2*dt*z)**2)
  M=2*dt*k*(sign*.8*sin(dt*z)+.8*sin(4*dt*z))
  for j in range(m):
   radius=1.4*(j+.5)/m
   l=vac+sign*c2*radius**2/d**2
   b=bond+dt**2*k*(sign*.8+3.2)*radius**2
   weight=radius*exp(-25*(radius**2+(z-p0)**2))
   norm+=weight
   F,F0=1.+0j,initial
   D,D0,V,V0,U,U0=0j,0j,0j,0j,0j,0j
   for t,g0 in enumerate(prop):
    g=g0-.04*l;temp=e[t%4];B=-25*(z-p0)*F+L*D
    u[t]+=weight*(L*(F.conjugate()*(delta*U+1j*eta*V)).real-temp*M*(delta*abs(F)**2-eta*(F.conjugate()*B).imag))
    V,V0=g*V-V0+.04*temp*(M*F+2*b*B),V
    U,U0=g*U-U0+.08*temp*b*F,U
    D,D0=g*D-D0-.04*F,D
    F,F0=g*F-F0,F
 vs=[q*.2*d/(norm*initial.imag) for q in u]
 return dict(dv=vs[-1]-vs[0],dx=dt*(sum(vs)-.5*(vs[0]+vs[-1])),v0=vs[0],point_ratio=(vs[-1]-vs[0])/(8*c2*eta))
if __name__=='__main__':
 out={}
 for key in launches:
  args=tuple(map(int,key.split('/')))
  lo=predict(*args,20);hi=predict(*args,40)
  hi['quadrature']=abs(lo['dv']/hi['dv']-1)
  print(key,hi,flush=True)
  out[key]=hi
 Path('forecast.json').write_text(json.dumps(out,indent=1))
