"""Dimensionless charged clock response on normalized R107 lattices."""
import math, cmath, json
from math import pi, log, acos, sin, cos, sqrt
from pathlib import Path
from product import dims, K, U, V, C, tau
h=.2
gamma=.001
def fp(x):return -.8+.2*log(abs(x))
eta=1+tau*fp(U)
ga,gb=2/(1+eta), 2*eta/(1+eta)
def temporal(l):
 x,y=1+eta-tau*l,1+1/eta-tau*l
 u=((x+y)**2-(x*y)**2)*.5
 t=acos(1-u) if l else 0
 a,b=tau*(x*y*y-x-y),tau*(y*x*x-x-y)
 adj=t/sin(t) if t else 1
 Eprime=2*adj*(a+b)/.64
 shift=-2*gamma*l*(ga*a+gb*b)/(.8*sin(t)) if l else 0
 return t/.8,Eprime,shift
def paired(l,phi,g):
 def step(u,v,c,d):
  for t,m in zip((U,V,-V,-U),(ga,gb,gb,ga)):
   x,y=fp(t+phi*m),fp(t-phi*m)
   z=(x+y)/2
   w=tau*(x-y)/2
   f=1-2*g*phi*m
   u,v,c,d=(2+tau*(z-f*l))*u+w*c-v,u,(2+tau*(z-f*(C-l)))*c+w*u-d,c
  return u,v,-c,-d
 M=[step(*[int(i==j) for j in range(4)]) for i in range(4)]
 y=sum(M[i][i] for i in range(4))*.5
 z=sqrt(.5*(sum(M[i][j]*M[j][i] for i in range(4) for j in range(4))+4)-y*y)
 w0=temporal(l)[0]
 return acos(min(((y+z)*.5,(y-z)*.5),key=lambda r:abs(r-cos(.8*w0))))/.8
def harper(r,q):
 if not r:return 2+2*cos(q),2*sin(q),1
 a=15-10*cos(2*pi*r/5)
 target=2+2*cos(5*q)
 t=3.
 for _ in range(14):
  t-=(t**5-10*t**3+a*t-target)/(5*t**4-30*t*t+a)
 b=5*t**4-30*t*t+a
 assert b>25 and abs(t**5-10*t**3+a*t-target)<1e-12
 return t,10*sin(5*q)/b,25/b
def direct(r,q,axis):
 x=q if axis=='x' else 0
 y=q if axis=='y' else 0
 w=cmath.exp(1j*x)
 z=[1.+0j]*5
 for _ in range(600):
  t=[(4+2*cos(2*pi*r*i/5+y))*z[i]+w*z[(i+1)%5]+w.conjugate()*z[i-1] for i in range(5)]
  a=sqrt(sum(abs(u)**2 for u in t))
  z=[u/a for u in t]
 l=K*(8-a)+4*sin(2.5*q)**2
 return l+(4*K*sin(q*.5)**2 if axis=='w' else 0)
def spatial(r,q,axis):
 if axis=='w':
  t=harper(r,0)[0]-4*sin(q/2)**2
  g,c=2*sin(q),1
 else:t,g,c=harper(r,q)
 return K*(4-t)+4*sin(2.5*q)**2,K*g+10*sin(5*q),25+K*c
def record(d,r,axis):
 s=3/d
 c2=s*h*h*(25+K)*temporal(0)[1]
 l,_,k=spatial(r,0,axis)
 w,e,B=temporal(l*s)
 curv=s*h*h*e*k/c2
 def sample(q):
  z,f,_=spatial(r,q,axis)
  a,t,b=temporal(z*s)
  return a,h*s*f*t/(2*a),b
 def measure(v):
  target=sqrt(c2)*v
  if v:
   right=next((j*.001 for j in range(1,351) if sample(.001*j)[1]>=target),None)
   if right is None:return dict(v=v,reached=False)
   left=right-.001
   for _ in range(48):
    mid=.5*(left+right)
    if sample(mid)[1]<target:left=mid
    else:right=mid
   q=.5*(left+right)
  else:q=0.
  a,V,b=sample(q)
  assert abs(V-target)<1e-11
  moving=a-q*target/h
  lam=s*spatial(r,q,axis)[0]
  trace_sum=2*(cos(.8*a)+cos(.8*temporal(C-lam)[0]))
  assert abs(trace_sum)>.001
  def deriv(p,g):return (paired(lam,p,g)-paired(lam,-p,g))/(2*p)
  return dict(v=v,reached=True,q=q,w=a,shift=b,v_abs=V,trace_sum=trace_sum,phase=moving/w,
              phase_over_ideal=moving/w/sqrt(1-v*v),lapse=-(1-v*v)*b/(gamma*moving),
              paired_error=abs(deriv(.01,gamma)/b-1),control=abs(deriv(.01,0)))
 def dc(x):
  return (temporal(s*spatial(r,x,axis)[0])[0]**2-w*w)/(x/h)**2/c2
 direct_curv=(4*dc(.001)-dc(.002))/3
 return dict(d=d,r=r,axis=axis,c0=sqrt(c2),ell=l*s,gap=w,curvature=curv,
             effective_speed=sqrt(curv),curvature_error=abs(curv-direct_curv),
             motion=[measure(v) for v in (0,.5,.68)])
if __name__=='__main__':
 checks=[]
 for r in (0,1,-1,2,-2):
  for axis in ('x','y','w'):
   for q in (0,.001,.02,.1,.17,.22):
    u=spatial(r,q,axis)[0]
    v=direct(r,q,axis)
    checks.append(dict(r=r,axis=axis,q=q,error=abs(u-v)))
 rows=[record(d,r,a) for d in dims for r in [1,2] for a in ('x','w') if d>2 or a=='x']
 for r in rows:
  print(r['d'],r['r'],r['axis'],*[round(r[k],7) for k in ('c0','gap','curvature')],*[round(m.get(k,0),7) for m in r['motion'] for k in ('phase_over_ideal','lapse')])
 motions=[m for r in rows for m in r['motion'] if m['reached']]
 diagnostics=dict(eigen=max(r['error'] for r in checks),curvature=max(r['curvature_error'] for r in rows),
                  paired=max(m['paired_error'] for m in motions),control=max(m['control'] for m in motions),
                  reached=len(motions),tested=len(rows)*3)
 print(diagnostics)
 Path('clocks.json').write_text(json.dumps(dict(rows=rows,checks=checks,diagnostics=diagnostics),indent=1)+'\n')
