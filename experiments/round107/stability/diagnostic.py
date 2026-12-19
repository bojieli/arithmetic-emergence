from decimal import Decimal as D,getcontext
from math import sqrt,acosh
getcontext().prec=44
H=D('.2');K=D('.20890894205034952');C=12*(1+K)
At=D('84.79318771573914');Bt=D('35.209983648649875')
biases=[D(0)]+[D(x)*s for x in ['.001','.01','.04','.08','.16','.20'] for s in [-1,1]]
def derivatives(a,b):
 p=(a+b).ln()/5-D('.8')
 r=(a-b).ln()/5-D('.8')
 return (p+r)/2,(p-r)/2
def onsite(a,b):
 f,r=derivatives(a,b)
 return (f-H)*b+r*a,(f-H)*a+r*b,f,r
def fit(phi):
 a,b,v=At,Bt,phi
 for j in range(8):
  w=2*phi-v
  f,g,d,e=onsite(a,v)
  l,m,r,t=onsite(b,w)
  x=50*(w-v)-f+l;y=25*(b-a)+C*a-g;z=25*(a-3*b)+C*b-m
  if max(abs(x),abs(y),abs(z))<D('1e-35'):break
  # Jacobian with columns (a,b,v).
  M=[[-e,t,-100-d-r,-x],[C-25-d,D(25),-e,-y],[D(25),C-75-r,t,-z]]
  M=M[1:]+M[:1]
  for i in range(3):
   M[i]=[k/M[i][i] for k in M[i]]
   for h in range(3):
    if h!=i:M[h]=[u-M[h][i]*s for u,s in zip(M[h],M[i])]
  a+=M[0][-1];b+=M[1][-1];v+=M[2][-1]
 else:raise AssertionError()
 return a,b,v,w,-(f+l)/2
def coefficients(orbit,gamma=D(0)):
 a,b,v,w,j=orbit
 ret=[]
 for u,y in ((a,v),(b,w),(-b,w),(-a,v)):
  d,e=derivatives(abs(u),y)
  ret.append((2+d/25,(2*gamma*y-1)/25,(e if u>0 else -e)/25))
 return ret
def invariants(coeff,x):
 a,b,c,d=([D(i==j) for i in range(4)] for j in range(4))
 for z,r,e in coeff:
  p=z+r*x;q=z+r*(C-x)
  a,b,c,d=([p*s+e*w-v for s,v,w in zip(a,b,c)],a,[q*w+e*s-f for w,f,s in zip(c,d,a)],c)
 M=[a,b,[-i for i in c],[-i for i in d]]
 tr=sum(M[i][i] for i in range(4))
 t2=sum(M[i][j]*M[j][i] for i in range(4) for j in range(4))
 d=2*t2-tr*tr+8
 return d,2-2*tr+(tr*tr-t2)/2,2+2*tr+(tr*tr-t2)/2,tr
def band(orbit):
 coeff=coefficients(orbit)
 def f(l):return invariants(coeff,l)[0]
 a,b=D(0),D('.001')
 for _ in range(45):
  l=(2*a+b)/3;r=(a+2*b)/3
  if f(l)<f(r):b=r
  else:a=l
 low=(a+b)/2
 delta,tplus,tminus,tr=invariants(coeff,low)
 def bisect(a,b):
  for _ in range(60):
   v=(a+b)/2
   if f(v)<0:b=v
   else:a=v
  return float((a+b)/2)
 ix,iy,invariant,j=invariants(coeff,D(0))
 def rate(d,tr):
  if d>=0:
   z=max(abs(tr+d.sqrt()),abs(tr-d.sqrt()))/4
   return acosh(max(1.,float(z)))/.8
  # For a complex x = cos(a+i b), cosh b = (|x−1| + |x+1|)/2.
  z=(((tr-4)**2-d).sqrt()+((tr+4)**2-d).sqrt())/8
  return acosh(max(1.,float(z)))/.8
 return dict(center=float(low),discriminant=float(delta),bounds=([bisect(D(0),low),bisect(D('.001'),low)] if delta<0 else []),center_rate=rate(delta,tr),uniform_rate=rate(ix,j),P2zero=float(iy))
if __name__=='__main__':
 for phi in biases[::2]:
  o=fit(phi)
  print(float(phi),list(map(float,o)),band(o))
