from exact import *
from decimal import Decimal as D,getcontext
import cmath
from math import acos,cos,pi,sin
def dec(x):return D(x.numerator)/x.denominator
def history(d,a,b,nonlinear=True):
 n,p=a,a-b
 y=[]
 for t in range(20*d):
  y.append(D('.032')*n/(1+n*n).sqrt())
  p,n=n,(2+D('.04')*dec(f[t%4]))*n-p-(D('.04')*n**5/d**4 if nonlinear else 0)
 return y
def detector(d,Y):
 k=D('.04')*D('.20890894205034952')/d**2
 g=[k*(1-2*y) for y in Y]
 a=[2+D('.04')*dec(x) for x in f]
 c=[2,(D(5).sqrt()-1)/2,(-D(5).sqrt()-1)/2,(-D(5).sqrt()-1)/2,(D(5).sqrt()-1)/2]
 ret=0
 for r in (1,2):
  for j in range(5):
   q=v=[D(1)]+[D(0)]*4
   b=[4-c[(r*i+j)%5] for i in range(5)]
   for t,m in enumerate(g):
    q,v=[a[t%4]*x-v[i]-m*(b[i]*x-q[i-1]-q[(i+1)%5]) for i,x in enumerate(q)],q
   ret+=(3-2*r)*q[0]/5
 return ret
def state(d,b,meta,prec):
 getcontext().prec=prec
 b=D(b)/d
 a=b*D(meta['slope'])
 target=detector(d,[D(0)]*(20*d))
 z=a
 r=detector(d,history(d,a,b))-target
 a-=r/D(meta['g'][0])
 for _ in range(8):
  w=detector(d,history(d,a,b))-target
  if abs(w)<D(10)**(9-prec):break
  a,z=z-r*(a-z)/(w-r),a
  r=w
 else:raise ValueError('solve')
 return a,w,target
def phase(d,r,y,v):
 c=[1.]*5
 for _ in range(300):
  x=[c[j-1]+c[(j+1)%5]+(4+2*cos(2*pi*j*r/5))*c[j] for j in range(5)]
  c=[z/x[0] for z in x]
 m=.20890894205034952*(8-x[0])/d**2
 a,b,u,w=1.,0.,0.,1.
 for t in range(4):
  z=2+.04*(float(f[t])-m)
  a,b,u,w=z*a-u,z*b-w,a,b
 theta=acos((a+w)/2)
 l=complex((cos(theta)-a)/b,-sin(theta)/b)
 q,p=1.,l
 z,tangent=1.,l
 dq,dp=0.,0.
 for t,(bias,nu) in enumerate(zip(y,v)):
  h=2+.04*(float(f[t%4])-m)
  q,p=(h+.08*m*float(bias))*q-p,q
  dq,dp=h*dq-dp+.08*m*nu*z,dq
  z,tangent=h*z-tangent,z
 def proj(q,p):return (p-q*l.conjugate())/(l-l.conjugate())
 return [-cmath.phase(proj(q,p)/proj(z,tangent))/(5*d*theta),-(proj(dq,dp)/proj(z,tangent)).imag/(5*d*theta)]
def solve(d,s,meta):
 a,w,base=state(d,s,meta,48)
 A,W,B=state(d,s,meta,64)
 assert abs(a-A)<D('1e-32') and abs(w)<D('1e-28')
 assert abs(float(B)-meta['vacuum'])<1.e-16
 b=D(s)/d
 y=history(d,A,b)
 simple=history(d,A,b,False)
 E=[dec(e[t%4])**2 for t in range(20*d)]
 mean=sum(x*z for x,z in zip(E,y))/sum(E)
 rms=(1-2*mean).sqrt()-1
 n=meta['slope']*float(b);old=n-float(b)
 v=[]
 for t in range(20*d):
  v.append(.032*n)
  n,old=(2+.04*float(f[t%4]))*n-old,n
 obs=[[float(rms),-meta['mean_along']*float(b)]]+[phase(d,r,y,v) for r in (1,2)]
 error=max(abs(x/z-1) for x,z in obs)
 print(d,s,*[x for x,z in obs],error)
 return dict(a=str(A),b=str(b),a_error=str(abs(a-A)),residual=str(W),low_precision=str(w),mean=float(mean),clock=obs,
  max_error=error,simple=max(abs(float(x-y)) for x,y in zip(y,simple)),linear_detector=float(detector(d,simple)-B))
if __name__=='__main__':
 meta=json.loads(Path('exact.json').read_text())
 out={k:{s:solve(int(k),s,v) for s in ('.0002','-.0002','.00005','-.00005')} for k,v in meta.items()}
 Path('examples.json').write_text(json.dumps(out,indent=1))
