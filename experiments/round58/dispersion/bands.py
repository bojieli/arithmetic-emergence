from forecast import *
import functools
B=math.tau/5
q=[1.0]*5
for _ in range(100):
 y=[(4+2*math.cos(B*i))*q[i]+q[(i+1)%5]+q[(i-1)%5] for i in range(5)]
 q=[a/y[0] for a in y]
corr=sum(u*v for u,v in zip(q,q[1:]+q[:1]))/sum(x*x for x in q)
@functools.lru_cache(None)
def band(theta,rx,ry):
 u=[complex(x) for x in q]
 a=[4+2*ry*math.cos(B*i) for i in range(5)]
 c=rx*cmath.exp(1j*theta)
 for j in range(120):
  z=[a[i]*u[i]+c*u[(i+1)%5]+c.conjugate()*u[(i-1)%5] for i in range(5)]
  n=math.sqrt(sum(abs(x)**2 for x in z))
  old=u;u=[x/n for x in z]
  if max(abs(x-y) for x,y in zip(u,old))<1e-14:break
 assert j<119
 derivative=-2*sum((c*u[(i+1)%5]*u[i].conjugate()).imag for i in range(5))
 return n-4,derivative
@functools.lru_cache(None)
def predict(w,v,d,exact):
 if d==0:return estimate(w,v,d)
 n=2 if d==2 else 1;z=math.sqrt(n);dt=.2;G=1/(1-v*v/1.01)
 b=.1/(4*1.01);rt=math.exp(-b*G*(v*dt)**2)
 def dispersion(k):
  val=der=0.
  for h,g in [(1.,1.),(.2,.25)]:
   r=math.exp(-b*h*h);s=math.exp(-b*h*h*(1+(G-1)/n));u=h/z;t=k*u
   mult=n if h==1 else (n-1 if exact else n-1+corr)
   val+=mult*g*(r-s*math.cos(t))
   der+=mult*g*s*math.sin(t)*u
   if h==.2 and exact:
    eig,df=band(t,s,r)
    val+=.5*g*(band(0,r,r)[0]-eig)
    der-=.5*g*df*u
  omega=math.acos((math.cos(w*dt)-dt*dt*val)/rt)/dt
  return omega,dt*der/(rt*math.sin(omega*dt))
 lo,hi=0.,1.
 assert dispersion(lo)[1]<v<dispersion(hi)[1]
 for _ in range(60):
  k=(lo+hi)/2
  if dispersion(k)[1]>v:hi=k
  else:lo=k
 return dispersion(k)[0]-v*k
def generate():
 verify('bands');verify('freeze')
 out=[]
 for p in json.loads(Path('predictions.json').read_text()):
  for r in p['cases']:
   if r['j']==0:continue
   w=r['pred'][1]['rest']['rate']
   v=p['v'];d=p['axis']
   out.append(dict(speed=p['nominal'],axis=d,R=r['R'],j=r['j'],scalar=r['pred'][1]['values']['contracted'],projected=predict(w,v,d,False),exact=predict(w,v,d,True)))
 return out
if __name__=='__main__':
 out=generate();print(corr,len(out))
 with open('bands.json','x') as f:json.dump(out,f,indent=2)
