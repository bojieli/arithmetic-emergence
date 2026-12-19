from matrix import *
from functools import lru_cache
cell=[eig(r,0.)[0] for r in (0,1,2)]
gamma=.032;kappa=.25*rho*sum(y**6 for y in e)
@lru_cache(None)
def continuum(eta,t,b,dt=.005):
 if b==4:return eta
 x,v=eta,0.
 def f(x):return -kappa*x**5
 for j in range(round(t/dt)):
  k=f(x);z=x+.5*dt*v;l=f(z);u=v+.5*dt*k;m=f(x+.5*dt*u);w=v+.5*dt*l;o=f(x+dt*w);a=v+dt*m
  x+=dt*(v+2*u+2*w+a)/6;v+=dt*(k+2*l+2*m+o)/6
 return x
@lru_cache(None)
def base(n,b,eta,T):
 x=y=eta;out=[]
 for j in range(round(5*n*T)+4):
  if j>=round(5*n*T):out.append(x)
  x,y=2*x-y+.04*(fp[j%4]*x-x**5/n**b),x
 return out
def test(n,b,eta,T,r,m,law):
 k=K0/n**2;p=2*pi*m/20;t=p*.2/n
 lam=k*cell[r]+axial(t,k,W-k)
 E=k*(cell[r]+4*(.8*sin(t/2)**2+.2*sin(2*t)**2)) if law else lam
 F=1. if r else D(lam)**2
 def sat(z):return z/sqrt(1+z*z)
 a,y,q,v=1.,0.,0.,1.
 for f,x in zip(fp,base(n,b,eta,T)):
  z=2+.04*(f-lam+F*(2*gamma*E*sat(x)-(0 if r else 5*x**4/n**b)))
  a,y,q,v=z*a-q,z*y-v,a,y
 measured=(math.acos(.5*(a+v))*n/.8)**2
 M=continuum(eta,T,b)
 B=rho*.25*sum(y*y*sat(y*M) for y in e)
 mu=K0*cell[r];L=mu+W*p*p;H=mu if law else L
 vac=alpha*L;gap=0. if r or b==4 else 5*kappa*M**4
 pred=vac-2*gamma*B*H+gap;lin=vac-2*gamma*beta*M*H+gap
 return dict(n=n,b=b,eta=eta,T=T,r=r,m=m,law=law,M=M,base=base(n,b,eta,T)[0],vac=vac,measured=measured,pred=pred,lin=lin,error=(measured-pred)/vac,gap=gap)
def calculate():
 rows=[];changes=[]
 for n in (1,4,16,64,128,256,512):
  for b in (4,2):
   for eta in (0.,.05,-.05,.2,-.2,.4,-.4):
    for T in (0,8):
     changes.append(abs(continuum(eta,T,b)-continuum(eta,T,b,.0025)))
     for law in (0,1):
      for r in (0,1,2):
       for m in ((0,2,4) if r else (2,4)):rows.append(test(n,b,eta,T,r,m,law))
 return dict(kappa=kappa,rows=rows,step=max(changes))
def controls():
 for n in (1,4,16):
  for b in (4,2):
   for eta in (.4,-.4):
    for T in (0,8):
     for law in (0,1):
      for m in (2,4):
       for amp in (.0001,.00005):yield (n,b,eta,T,law,m,amp)
if __name__=='__main__':Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')
