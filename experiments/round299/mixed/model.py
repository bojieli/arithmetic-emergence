"""One mode at each of three sites in momentum space. Tensor indices use R283 packing."""
import sys
sys.path.insert(0,'../../round283/backreaction')
from dynamics import *
import random
cache=lru_cache(None)
zero=(0j,)*10
base=(.8+.2j,-.3+.7j,.61-.19j)
second=(.16-.23j,.45+.17j,-.31+.27j)
def total(v):return tuple(map(sum,zip(*v)))
def norm(v):return hypot(*[abs(z)for z in v])
def metric(A):return tuple(rev(v)for v in A)
def scale(a,z):return tuple(vector(v,z)for v in a)
def combine(a,b,s=1):return tuple(plus(x,y,s)for x,y in zip(a,b))
def vmax(a):return max(map(norm,a))
def actionprod(a,b):return sum(inner(x,y).real for x,y in zip(a,b))
def pack(T):return tuple(T[i][j]*(1 if i==j else sqrt(2))for i,j in idx)
def wave(packet,n):return tuple(sum(a*exp(-1j*s*t*n) for s,a in signs.items())for t,signs in packet)
class System:
 def __init__(self,r,e,u=.19,triangle=False):
  k=[(u,.23,.11),(-u,.23,.11),(u,-.23,.11)]
  self.ab=[(0,1),(0,2)]+([(1,2)] if triangle else [])
  self.info=[pair_info(r,k[i],k[j],e)for i,j in self.ab]
  self.t,self.w,self.z=self.info[0][0][:3]
  self.d=[d for t,d in self.info]
  self.L=[dot(d,d)for d in self.d]
  self.F=[t[3]for t,d in self.info]
  self.r=r;self.e=e
 def prepare(self,case,rad=False):
  signs=[({1:a}if case=='+'else {-1:a}if case=='-'else {1:a,-1:b})for a,b in zip(base,second)]
  y=cache(lambda n:tuple(sum(a*exp(-1j*s*self.t*n)for s,a in D.items())for D in signs))
  modes=[];gap=100
  for j,((x,z),F,d,L)in enumerate(zip(self.ab,self.F,self.d,self.L)):
   terms=[]
   for s,a in signs[x].items():
    for t,b in signs[z].items():
     omega=(t-s)*self.t
     den=L-4*sin(omega/2)**2
     gap=min(gap,abs(den));assert abs(den)>1e-9
     S=force(F,(a,a*exp(-1j*s*self.t)),(b,b*exp(-1j*t*self.t)))
     terms.append((omega,vector(S,1/den)))
   if rad and j<2:
    # The two transfers are axial in X and Y. The W entry is one transverse diagonal.
    terms.append(((-1)**j*2*asin(sqrt(L)/2),tuple((.21+.13j)*((i==k==3)-(i==k==2-j)) for i,k in idx)))
   modes.append(terms)
  V=cache(lambda n:tuple(total(vector(v,exp(1j*t*n))for t,v in row)for row in modes))
  return y,V,gap
 def D(self,V,n):
  return tuple(divergence(a,b,c,d)for a,b,c,d in zip(V(n-1),V(n),V(n+1),self.d))
 def kinetic(self,x,n):
  return tuple(self.w*(a-self.z*b+c) for a,b,c in zip(x(n-1),x(n),x(n+1)))
 def source(self,x,y):return tuple(force(F,(x[i],y[i]),(x[j],y[j]))for F,(i,j)in zip(self.F,self.ab))
 def B(self,x,u,n):
  return tuple(plus(force(F,(x(n)[i],x(n+1)[i]),(u(n)[j],u(n+1)[j])),force(F,(u(n)[i],u(n+1)[i]),(x(n)[j],x(n+1)[j]))) for F,(i,j)in zip(self.F,self.ab))
 def bstar(self,x,W,n):
  f=[0j]*3
  for j,(i,k)in enumerate(self.ab):
   for a in (0,1):
    for b in (0,1):
     F=self.F[j][2*a+b]
     f[i]+=conj(inner(W(n-a)[j],F))*x(n-a+b)[k]
     f[k]+=inner(W(n-b)[j],F)*x(n-b+a)[i]
  return tuple(f)
 def numerical(self,x,W,n):
  # ± real and imaginary perturbations of the matter interaction action
  def eval_at(i,v):
   y=list(x(n));y[i]+=v
   return actionprod(W(n),self.source(y,x(n+1)))+actionprod(W(n-1),self.source(x(n-1),y))
  return tuple(sum(t*(eval_at(i,t)-eval_at(i,-t))/2 for t in (1,1j))for i in range(3))
 def M(self,x,h,n):
  v=[]
  for F,(a,b)in zip(self.F,self.ab):
   def term(m,i):
    z=(0,1) if i else (1,0)
    phi=lambda a:(x(m-i)[a],x(m+1-i)[a])
    return unpack(plus(force(F,vector(z,h(n+i)[a]/self.w),phi(b)),force(F,phi(a),vector(z,h(n+i)[b]/self.w))))[0]
   v.append((term(n+2,1)[0],*[-p for p in term(n-1,0)[1:]]))
  return tuple(v)
 def mstar(self,x,q,n):
  result=[0j]*3
  for i,(a,b) in enumerate(self.ab):
   for j,p in [(1,(q(n-1)[i][0],)+(0j,)*9),(0,(0j,)+tuple(-s/sqrt(2)for s in q(n)[i][1:])+(0j,)*6)]:
    for k in (0,1):
     result[a]+=conj(inner(p,self.F[i][2*j+k]))*x(n-1+j+k)[b]/self.w
     result[b]+=inner(p,self.F[i][2*k+j])*x(n-1+j+k)[a]/self.w
  return tuple(result)
def right(d,q,old):
 L=dot(d,d)
 h=vector(d,-1j*q[0]/L);o=vector(d,-1j*old[0]/L)
 v=plus(q[1:],plus(h,o,-1),-1)
 return tuple(0j if i==j==0 else sqrt(2)*h[j-1] if i==0 else -1j*(1 if i==j else sqrt(2))*((d[i-1]*v[j-1]+d[j-1]*v[i-1])/L-d[i-1]*d[j-1]*dot(d,v)/L**2) for i,j in idx)
def rightop(sys,q,n):
 return tuple(right(d,v,u)for d,v,u in zip(sys.d,q(n),q(n-1)))
def rightstar(sys,W,n):
 unit=[tuple(float(i==j)for i in range(4))for j in range(4)]
 return tuple(tuple(inner(right(d,x,zero),W(n)[j])+inner(right(d,zero,x),W(n+1)[j])for x in unit)for j,d in enumerate(sys.d))
def mask(V,k):
 return cache(lambda n:tuple(a if i==k else zero for i,a in enumerate(V(n))))
def peak(sys,x,W):
 b=cache(lambda n:sys.bstar(x,W,n))
 p=cache(lambda n:rightstar(sys,W,n))
 y=cache(lambda n:sys.mstar(x,p,n))
 a=cache(lambda n:sys.kinetic(y,n))
 q=cache(lambda n:sys.M(x,lambda j:plus(a(j),b(j),-1),n))
 return cache(lambda n:combine(rightop(sys,q,n),sys.B(x,y,n),-1)),b,y
