import math,sys
from math import sin,cos,pi,acos,log
K=.20890894205034952;A=84.79318771573914;B=35.209983648649875
fp=lambda i:-.8+.2*log((A,B,B,A)[i%4])
e=[1,1+.04*fp(0),1+.04*fp(0),1]
a0=.09246185779340476
cases={'main':(800,320,a0,.001,.01),'off':(800,320,a0,0,.01),'reverse':(800,320,a0,-.001,.01),
 'large':(1000,320,a0,.001,.01),'sign':(800,320,-a0,.001,.01),
 'halfsource':(800,320,.5*a0,.001,.01),'halfprobe':(800,320,a0,.001,.005),
 'early':(800,280,a0,.001,.01),'late':(800,360,a0,.001,.01)}
def design(r,high):
 a=[1.]*5
 for _ in range(400):
  b=[a[(j+1)%5]+a[(j-1)%5]+(4+2*cos(2*pi*r*j/5))*a[j] for j in range(5)]
  a=[v/b[0] for v in b]
 l=K*(8-b[0])
 if high:l=12*(1+K)-l
 u,t,v,w=1,0,0,1
 for k in range(4):
  g=2+.04*(fp(k)-l)
  u,t,v,w=g*u-v,g*t-w,u,t
 theta=acos((u+w)/2)
 return l,theta/.8,(cos(theta)-u)/t,-sin(theta)/t,a
def strength(amp):
 l,o,re,im,cell=design(1,True)
 f,p=1.,complex(re,im)
 z=0
 for k in range(4):
  z+=e[k]*abs(f)**2
  f,p=(2+.04*(fp(k)-l))*f-p,f
 return .001*l*amp**2*sum(x*x for x in cell)/5*pi**1.5*7.5**3*z/(2*sum(x*x for x in e))
def trials(key):
 out=[]
 for d in ([40,32,48] if key in ('main','off','reverse') else [40]):
  for mode in ([0,1,2,3] if key=='main' and d==40 else [0,1]):
   for sign in ([1,-1,0] if mode==1 else [1,-1]):out.append((5*d,mode,sign))
 return out
if __name__=='__main__':
 key=sys.argv[1]
 n,T,a,g,b=cases[key]
 _,_,ar,ai,ac=design(1,True)
 _,_,br,bi,bc=design(2,False)
 rows=trials(key)
 print(n)
 print(T,len(rows),a,g,b,ar,ai,br,bi,*ac,*bc,*[v for row in rows for v in row])
