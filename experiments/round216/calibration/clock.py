from pulse import *
import cmath
@lru_cache(None)
def setup(d,r):
 cell=[1.]*5
 for i in range(400):
  q=[cell[(j-1)%5]+cell[(j+1)%5]+(4+2*cos(2*pi*j*r/5))*cell[j] for j in range(5)]
  cell=[y/q[0] for y in q]
 lam=K0*(8-q[0])/d**2
 a,b,u,v=1.,0.,0.,1.
 for t in range(4):
  f=2+.04*(fp(t)-lam)
  a,b,u,v=f*a-u,f*b-v,a,b
 theta=acos((a+v)/2)
 return complex((cos(theta)-a)/b,-sin(theta)/b),cell,theta
def patch(d,r,j,P):
 predecessor,cell,theta=setup(d,r)
 K=K0/d**2
 sites=[(x,y) for x in range(-2,3) for y in range(-2,3)]
 original={(x,y):cell[(x+j)%5]*cmath.exp(2j*pi*r*j*y/5) for x,y in sites}
 q=original
 old={i:v*predecessor for i,v in q.items()}
 for t in range(4):
  new={}
  for i in sites:
   x,y=i
   f=fp(t)*q[i]
   for a,z in trans:
    l=tuple((k+2)%5-2 for k in move(i,a,z))
    w=K*((abs(z)==1)-(.8 if abs(z)==1 else .2)*float(P(t,x,y,0)+P(t,*l,0)))
    f-=w*(q[i]-q[l]*(cmath.exp(2j*pi*r*x*z/5) if a==1 else 1))
   new[i]=2*q[i]-old[i]+.04*f
  old,q=q,new
 l=predecessor.conjugate()
 amp=sum(original[i].conjugate()*(old[i]-l*q[i]) for i in sites)/(predecessor-l)/sum(abs(z)**2 for z in original.values())
 return -cmath.phase(amp*cmath.exp(1j*theta))/theta
def sector(d,r,P,p):
 launch=patch(d,r,0,lambda *args:p)
 actual=[patch(d,r,j,P) for j in range(5)]
 mean=fsum(actual)/5
 return dict(forecast=launch,values=actual,average=mean,spread=max(actual)-min(actual),relative=abs(launch/mean-1) if mean else None)
def controls():
 rows=[]
 for d in (1,2,3):
  for bias in ('0','.0001','-.0001'):
   v=constant(bias)
   z=pulse(d,v,0)
   assert abs(z['estimate']-z['target'])<1.e-23
   q=[sector(d,r,v,z['p']) for r in (1,2)]
   assert max(abs(k['average']-k['forecast']) for k in q)<1.e-13
   if bias=='0':assert max(abs(k['average']) for k in q)<1.e-13
   rows.append([d,bias,z,q])
 return rows
if __name__=='__main__':
 q=controls()
 Path('controls.json').write_text(json.dumps(q,indent=1))
