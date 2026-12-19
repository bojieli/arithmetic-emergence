"""Independent transfer-product and Hermitian-matrix tests."""
from math import sqrt,cos,sin,asin,acos,pi,tau,log,hypot
import random,ctypes as C,ctypes.util
K=.20890894205034952
eta=1+.04*(.2*log(84.79318771573914)-.8)
m=2+eta+1/eta
D=m*(m-2)/8
cap=12*(1+K)
beta=1/cap-(3*(-2*m-(m-2)*(m+2))/(2*m*(m-2))+2*m*(m-2)/4)/25
def phase(l):
 u=l/25
 Q=(m-2-u)*(2*m-(m+2)*u+u*u)
 return 2*asin(.5*sqrt(u*Q))
def scaled_der(l):
 u=l/25
 Q=(m-2-u)*(2*m-(m+2)*u+u*u)
 d=2*(m-2*u)*(m-2-m*u+u*u)
 return .2*d/sqrt(Q*(4-u*Q))
def clock(l):
 a,b,c,d=1.,0.,0.,1.
 for v in [eta,1/eta,1/eta,eta]:
  h=1+v-.04*l
  a,b,c,d=h*a-c,h*b-d,a,b
 return acos(max(-1,min(1,(a+d)/2)))
def weights(e):return K*e*e,1+K-K*e*e
def smooth(e):
 k,h=weights(e);return sqrt(D*(h+k/25))
solve=C.CDLL(C.util.find_library('lapack')).zheev_
def XY(r,x,y):
 M=(C.c_double*50)()
 for i in range(5):
  M[12*i]=2*cos(y+tau*r*i/5)
  u=2*(5*i+(i+1)%5);v=2*(5*((i+1)%5)+i)
  M[u]=M[v]=cos(x);M[u+1]=-sin(x);M[v+1]=sin(x)
 w=(C.c_double*5)();I=C.c_int;ptr=C.byref;info=I()
 solve(b'N',b'U',ptr(I(5)),M,ptr(I(5)),w,(C.c_double*30)(),ptr(I(15)),(C.c_double*15)(),ptr(info))
 assert not info.value
 return list(w)
def bands(r,e,p):
 k,h=weights(e);x,y,z=p
 v=sum(4*h*sin(2.5*t)**2 for t in p)
 g=[10*h*sin(5*t) for t in p]
 if r==0:
  return [(v+k*sum(4*sin(.5*t)**2 for t in p),[a+2*k*sin(t)for a,t in zip(g,p)])]
 v+=k*(4+4*sin(.5*z)**2);g[2]+=2*k*sin(z)
 out=[]
 for t in XY(r,x,y):
  f=5*t**4-30*t*t+15-10*cos(tau*r/5)
  out.append((v-k*t,[g[0]+10*k*sin(5*x)/f,g[1]+10*k*sin(5*y)/f,g[2]]))
 return out
def sample():
 rng=random.Random(258)
 print('beta %.12g c_limit %.12g'%(beta,smooth(0)))
 print('epsilon c samples max_neutral_ratio max_charged_ratio max_edge_ratio max_abs_fd_error')
 for e in (1,.5,.125,.03125,1/128):
  count=0;ratio=[0,0];edge=0.;err=0.
  for r in range(5):
   for j in range(400):
    p=[rng.uniform(-pi,pi)for _ in range(3)]
    if j<60:p=[a*10**(-1-j/10)for a in p]
    if 60<=j<120:p=[pi+a*10**(-1-(j-60)/10)for a in p]
    if j==120:p=[pi]*3
    if j==121:p=[0]*3
    modes=bands(r,e,p)
    check=j>=121 and j<201
    if check:
     ds=2e-6
     diff=[]
     for i in range(3):
      left,right=[[clock(l)for l,g in bands(r,e,[u+sign*ds*(k==i) for k,u in enumerate(p)])]for sign in (-1,1)]
      diff.append([(b-a)/(8*ds) for a,b in zip(left,right)])
    for idx,(l,g) in enumerate(modes):
     if l==0:continue
     count+=1
     speed=[a*scaled_der(l)/(4*sqrt(l))for a in g]
     s=hypot(*speed)/smooth(e)
     assert s*s<=1-beta*l+1e-12
     ratio[int(r!=0)]=max(ratio[int(r!=0)],s)
     if l>cap-.05:edge=max(edge,s)
     if check:err=max(err,max(abs(a-row[idx])for a,row in zip(speed,diff)))
  print(' '.join('%.12g'%v for v in [e,smooth(e),count,*ratio,edge,err]))
  assert err<1e-6
if __name__=='__main__':sample()
