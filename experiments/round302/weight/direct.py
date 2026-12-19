import cmath,math,json
from math import pi,sin,cos
from pathlib import Path
W=1.20890894205034952
alpha=1.000009269267905;beta=1.0017763368134887;mu=.2887050573598009
def run(n,z,channel):
 N=19;dt=.05;M=n*n
 rows=[(i%n,i//n) for i in range(M)]
 def at(x,y):return x%n+n*(y%n)
 v=[(1,4/3),(-1,4/3),(2,-1/12),(-2,-1/12)]
 edges=[[(at(x+j,y),w) for j,w in v]+[(at(x,y+j),w) for j,w in v] for x,y in rows]
 def grad(g,axis):
  return [(8*(g[at(x+1,y)]-g[at(x-1,y)])-(g[at(x+2,y)]-g[at(x-2,y)]))/12 if axis==0 else (8*(g[at(x,y+1)]-g[at(x,y-1)])-(g[at(x,y+2)]-g[at(x,y-2)]))/12 for x,y in rows]
 def evolved(g):
  d=grad(g,1)
  return [alpha*(W*(sum(w*(g[j]-g[i]) for j,w in E)+2j*z*d[i]-z*z*g[i])-mu*g[i]) for i,E in enumerate(edges)]
 def mean(j):
  return [.5+sin(2*pi*(x+.12*j)/n)*(.7+.2*cos(2*pi*y/n))+.1*cos(4*pi*(x-y)/n) for x,y in rows]
 def force(g,b):
  if channel==0:return [u*x for u,x in zip(g,b)]
  d=grad(g,1);e=grad([u*x for u,x in zip(g,b)],1)
  return [W*(sum(w*(b[i]+b[k])*(g[i]-g[k]) for k,w in E)+2*z*z*b[i]*g[i]-2j*z*(b[i]*d[i]+e[i])) for i,E in enumerate(edges)]
 def im(a,b):return (a.conjugate()*b).imag
 def inner(g,h):return sum(im(x,y) for x,y in zip(g,h))
 def density(g,h):
  if channel==0:return [im(x,y) for x,y in zip(g,h)]
  d=grad(g,1);e=grad(h,1)
  return [sum(w*im(g[i]-g[k],h[i]-h[k]) for k,w in E)+2*z*z*im(g[i],h[i])+2*z*(d[i].conjugate()*h[i]-g[i].conjugate()*e[i]).real for i,E in enumerate(edges)]
 g=[[cmath.exp(2j*pi*(x+y)/n)*(.7+.4*cos(2*pi*x/n)+.05j*sin(2*pi*y/n)) for x,y in rows]]
 r=[0j]*M;prior=r
 for j in range(N):
  t=g[j];b=mean(j);F=force(t,b);l=evolved(r);m=evolved(t)
  if j==0:
   r=[.5*dt*dt*beta*x for x in F]
   g.append([(1-.7j*dt)*x+.5*dt*dt*y for x,y in zip(t,m)])
  else:
   r,prior=[2*x-y+dt*dt*(a+beta*f) for x,y,a,f in zip(r,prior,l,F)],r
   g.append([2*x-y+dt*dt*a for x,y,a in zip(t,g[j-1],m)])
 d=grad(g[N],0)
 end=-2*sum(b*im(x,y) for x,y,b in zip(g[N],d,mean(N))) if channel else 0.
 direct=2*inner(r,d)+end
 a=[0j]*M;h=[dt*x for x in d];convolution=0.
 for j in range(N-1,-1,-1):
  convolution+=2*beta*dt*(.5 if j==0 else 1)*sum(x*y for x,y in zip(mean(j),density(g[j],h)))
  h,a=[2*x-y+dt*dt*f for x,y,f in zip(h,a,evolved(h))],h
 fixed=end+(W if channel else 1.)*convolution
 return dict(n=n,z=z,channel=channel,signal=direct,fixed=fixed,raw=end+convolution,endpoint=end,error=abs(fixed-direct)/max(1.,abs(direct)),raw_error=abs(end+convolution-direct)/max(1.,abs(direct)),end_error=abs((W-1)*end)/max(1.,abs(direct)))
if __name__=='__main__':
 rows=[run(n,z,c) for n in (16,32) for z in (0.,-.53,.76) for c in (0,1)]
 e=max(x['error'] for x in rows);u=max(x['raw_error'] for x in rows if x['z']);v=max(x['end_error'] for x in rows)
 print(e,u,v);assert e<1e-10 and u>1e-4 and v>1e-4
 if __import__('sys').argv[1:]:Path('validation.json').write_text(json.dumps(rows,indent=2)+'\n')
