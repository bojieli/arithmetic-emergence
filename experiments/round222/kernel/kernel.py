from config import *
from cell import forecast
def dot(x,y):return fsum(a*b for a,b in zip(x,y))
def signal(d,P):
 T=20*d;K=K0/d**2
 out=0.
 for r in (1,2):
  for j in range(5):
   q=[1.,0.,0.,0.,0.]
   v=q
   b=[4-2*cos(2*pi*(j+r*x)/5) for x in range(5)]
   for t,p in enumerate(P):
    m=.04*K*(1-2*p)
    q,v=[(2+.04*fp(t))*y-v[x]-m*(b[x]*y-q[x-1]-q[(x+1)%5]) for x,y in enumerate(q)],q
   out+=(3-2*r)*q[0]/5
 return out
def gradient(d):
 # Forward vacuum trajectory and transpose impulse at t+1 propagated to final time.
 T=20*d;K=K0/d**2
 g=[0.]*T
 for r in (1,2):
  for j in range(5):
   b=[4-2*cos(2*pi*(j+r*x)/5) for x in range(5)]
   def H(q):return [K*(b[x]*y-q[x-1]-q[(x+1)%5]) for x,y in enumerate(q)]
   def step(t,v,q):return [(2+.04*fp(t))*x-y-.04*z for x,y,z in zip(q,v,H(q))]
   q=[1.,0.,0.,0.,0.];v=q
   h=[]
   for t in range(T):
    h.append(H(q))
    q,v=step(t,v,q),q
   u=[(3-2*r)/5,0.,0.,0.,0.];v=[0.]*5
   for t in reversed(range(T)):
    g[t]+=.08*dot(u,h[t])
    u,v=step(t,v,u),u
 return g
def check(d):
 g=gradient(d)
 s=fsum(g)
 assert abs(s/forecast(d)['slope']-1)<1.e-6
 T=20*d
 z=[soft[t%4]**2 for t in range(T)]
 k=[x/s for x in g]
 a=[x/fsum(z) for x in z]
 osc=[cos(2*pi*t/T)+.4*sin(4*pi*t/T) for t in range(T)]
 def slopes(x,p):
  l,r=(signal(d,[sign*p*v for v in x]) for sign in (1,-1))
  return .5*(l-r)/p,.5*(l+r)-signal(d,[0.]*T)
 measured=slopes(osc,1.e-5)[0]
 assert abs(measured-dot(g,osc))<1.e-7
 v=[x-y*dot(k,a)/dot(k,k) for x,y in zip(a,k)]
 v=[x/max(map(abs,v)) for x in v]
 worst=[copysign(1.,x-y) for x,y in zip(a,k)]
 blind=[]
 for p in (1.e-3,5.e-4,1.e-4,1.e-5):
  r,bias=slopes(v,p)
  blind.append(dict(p=p,positive=r*p+bias,negative=-r*p+bias,antisymmetric=r*p,
      common=bias,linear_input=p*dot(a,v),linear_return=p*dot(g,v)))
 out=dict(g=g,k=k,a=a,slope=s,l1=fsum(map(abs,k)),worst=dot(a,worst)-dot(k,worst),
  centroid=dot(k,[.2*t/d for t in range(T)]),mean_centroid=dot(a,[.2*t/d for t in range(T)]),
  minimum=min(k),maximum=max(k),blind=v,controls=blind)
 print(d,out['slope'],out['l1'],out['worst'],out['centroid'],blind[0])
 return out
if __name__=='__main__':
 q={d:check(d) for d in (1,2,3)}
 Path('kernels.json').write_text(json.dumps(q,indent=1))
