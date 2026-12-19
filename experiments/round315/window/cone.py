from math import pi,fsum
import sys,json,cmath
sys.path.insert(0,'../../round304/ward')
from lattice import *
def quad(m):
 out=[]
 for i in range(m):
  z=cos(pi*(i+.75)/(m+.5))
  for _ in range(16):
   a,b=1.,z
   for k in range(2,m+1): a,b=b,((2*k-1)*z*b-(k-1)*a)/k
   d=m*(a-z*b)/(1-z*z)
   y=z-b/d
   if abs(y-z)<3e-16:break
   z=y
  out.append(((1-z)/2,1/((1-z*z)*d*d)))
 assert abs(sum(w for _,w in out)-1)<1e-12
 return out
def W(t,N):
 def raw(x):
  y=x/2;h=y/N if N else 0
  return cmath.exp(1j*(y-h))*(sin(y)/(N*sin(h)if N else y) if y else 1.)
 return raw(t)-.5*(raw(t-2*pi)+raw(t+2*pi))
def mode(n,u,phi,sg):
 # u=1−cos(theta)
 b=.6*sqrt(u*(2-u));p=shell(n,0,(b*cos(phi),b*sin(phi),.6*(1-u)),1)
 k=shell(n,0,(0.,0.,.4*sg),sg)
 a=plus(p,k)
 f=contract(tt(skew(n,k),0),F(n,0,p,a,2))
 w=freq(n,0,a[1:]);z=-a[0]
 r=sin(.8*z/n)/sin(.8*w/n) if n else z/w
 return f/den(n,0,a),z,w,r
def reference(n):return freq(n,0,(0.,0.,.6))+freq(n,0,(0.,0.,.4))
def read(n,T,mode,ref):
 v,z,w,r=mode
 N=round(T*n/.8) if n else 0
 def part(d):return W((ref-d)*T,N)*v+W((ref+d)*T,N)*v.conjugate()
 return part(z)-.5*(1+r)*part(w)-.5*(1-r)*part(-w)
def detector(u,phi,R):
 a=.6*sqrt(u*(2-u))*R
 x,y=a*cos(phi),a*sin(phi)
 return -2*sin((x+y)/2)*sin((x-y)/2)
def sweep(n,width,m,l):
 U=2*sin(.1/width)**2
 arms=(1,n)if width==n else (1,)
 times=(25.6,25.6*n*n)
 out={(t,r):[0j]*4 for t in times for r in arms}
 stops=[1.]
 if width==1:
  while stops[0]*n*n>40:stops.insert(0,stops[0]/4)
 stops.insert(0,0.)
 for lo,hi in zip(stops,stops[1:]):
  for x,b in quad(m):
   u=U*(lo+(hi-lo)*x)
   for y,cw in quad(l):
    phi=pi*y/4;wt=b*cw*(hi-lo)
    for j,N in enumerate((0,n)):
     ref=reference(N)
     for i,sg in enumerate((1,-1)):
      v=mode(N,u,phi,sg)
      for t in times:
       a=read(N,t,v,ref)
       for r in arms:out[t,r][2*j+i]+=a*wt*detector(u,phi,20*r/c)
 for (t,r),y in out.items():
  a,b=sum(y[:2]),sum(y[2:])
  print(n,width,t,r,abs(a),abs(b),abs(b/a-1),abs(y[-1]/b),a.real,a.imag,b.real,b.imag,flush=True)
 for func in (onshell,metric,cell,freq):func.cache_clear()
if __name__=='__main__':
 m,l=map(int,sys.argv[1:])
 for n in [4,8,16,32,64,128]:
  for width in (n,1):sweep(n,width,m,l)
