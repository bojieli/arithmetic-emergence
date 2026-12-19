from core import *
import random
I=range(4);M=range(-2,3)
A=shape(0)[2]**2/.64
c=sqrt(A*(1+K))
def mu(m):return 4*A*K*sin(pi*m/5)**2
def mass2(r,b):return A*K*cell(r,0.,0.)[0][b]
def mat(f):return [[f(i,j)for j in I]for i in I]
def norm4(t):return hypot(*(abs(x)for row in t for x in row))
def diff(a,b):return norm4(mat(lambda i,j:a[i][j]-b[i][j]))
def add(a,b):return mat(lambda i,j:a[i][j]+b[i][j])
def shift(p,t):return (p[0],p[1]+t*tau/5,p[2],p[3])
def neg(x):return tuple(-t for t in x)
def filt(x):return ((1+2*cos(x)+2*cos(2*x))/5)**2
def metric(e,w):
 h=.2*e;H=4*h;k=K*e**2;J=1+K-k
 d=[2*sin(p/2)/(h if i else H)for i,p in enumerate(w)]
 l=features(0,0,e,w[1:])[0]
 u=l/25;m=2+eta+1/eta
 f=.02*(m-2-u)*(2*m-(m+2)*u+u*u)
 g=[-1]+[f/8*(k+25*J*filt(p))for p in w[1:]]
 L=sum(g[i]*d[i]**2 for i in (1,2,3))
 corr=mat(lambda i,j:(int(i==j)*g[i]*L-g[i]*g[j]*d[i]*d[j])/4 if i*j else 0.)
 return d,g,L-d[0]**2,corr
def fourier(r,b,x):
 v=cell(r,x[1],x[2])[1][b]
 return [sum(t*exp(-1j*tau*j*k/5)for k,t in enumerate(v))/sqrt(5)for j in range(5)]
def ff(r,b,x,y,m):
 a=cell(r,x[1],x[2])[1][b];d=cell(r,y[1],y[2])[1][b]
 return sum(t*u.conjugate()*exp(-1j*tau*m*j/5)for j,(t,u)in enumerate(zip(a,d)))
def vertex(r,b,e,p,q,m,literal):
 w=shift(tuple(u-v for u,v in zip(p,q)),m)
 d,g,s,C=metric(e,w)
 W=ff(r,b,p,q,m)
 if literal:
  a=fourier(r,b,p);a2=fourier(r,b,q)
  mats=[]
  for i in range(5):
   j=(i-m)%5
   S=kernel(r,b,e,shift(p,i),neg(shift(q,j)))[0]
   parity=(-1)**((i-j-m)//5)
   mats.append(mat(lambda u,v:S[u][v]*a[i]*a2[j].conjugate()*parity**((u==1)+(v==1))))
  T=mat(lambda i,j:sum(s[i][j]for s in mats))
 else:
  S=kernel(r,b,e,p,neg(q))[0]
  t=sin((p[1]-q[1])/2)/sin(w[1]/2) if m else 1.
  T=mat(lambda i,j:S[i][j]*W*t**((i==1)+(j==1)))
 return [T,add(T,mat(lambda i,j:C[i][j]*W))],d,g,s,filt(w[1])
def field(T,G,s):
 tr=sum(T[i][i]/G[i]for i in I)
 return mat(lambda i,j:(2*T[i][j]/G[i]/G[j]-(i==j)*tr/G[i])/s)
def kin(r,b,e,Q,v,U):
 m=mass2(r,b);P=v*sqrt((m+U**2+Q**2/4)/(1-v*v))
 def modeat(a,bz):
  return mode(r,b,e,(a*.2*e*Q/(2*c),.2*e*P/c,bz*.2*e*U/c))
 return modeat(1,1),modeat(-1,1),modeat(-1,-1),modeat(1,-1)
def folded(r,b,e,Q,v,U,literal=False):
 x,y,z,w=kin(r,b,e,Q,v,U)
 assert abs(x[0]+z[0]-y[0]-w[0])<1e-12
 ans=[]
 for m in M:
  L,d,G,s,f=vertex(r,b,e,x,y,m,literal)
  R,j,_,_,_=vertex(r,b,e,z,w,-m,literal)
  assert hypot(*(t+u for t,u in zip(d,j)))<1e-10 and s>0
  def amp(T,V):
   a=field(T,G,s)
   exchange=sum(a[i][k]*V[i][k]for i in I for k in I)
   assert abs(exchange.imag)<1e-6
   return exchange.real,abs(a[1][1])/2
  bare,raw=amp(L[0],R[0])
  corrected,raw2=amp(L[1],R[1])
  ans.append((bare,corrected,corrected*f*f,raw,raw2))
 return ans
def cont(r,b,Q,v,U):
 t=mass2(r,b);w=U**2;P2=v*v*(t+w+Q*Q/4)/(1-v*v)
 x=(0.,0.,0.,0.)
 N=t*t+8*t*w+8*w*w+Q*Q*(2*w+t)
 out=[]
 for m in M:
  a=abs(ff(r,b,x,x,m))**2
  corrected=a*(N+mu(m)*(t+P2+w))/(Q*Q+mu(m))
  out.append((corrected-a*(t+P2+w),corrected,corrected*(m==0)))
 return out
def total(rows,j):return sum(row[j] for row in rows)
def test():
 rng=random.Random(268)
 print('n comparisons max_raw_error max_canonical_error max_divergence max_static_amp_err')
 for n in (8,32,128,512):
  e=1/n
  stats=[0.]*4;cnt=0
  for r in (1,2):
   for b in range(5):
    for sign in (-1,1):
     def make(s,t):return mode(r,b,e,tuple(.2*e*s*rng.uniform(.2,1.3)for _ in range(3)),t)
     x=make(1,1);y=make(-1,sign)
     for m in M:
      V,d,g,s,f=vertex(r,b,e,x,y,m,True);W=vertex(r,b,e,x,y,m,False)[0]
      canon=lambda a:mat(lambda i,j:a[i][j]/sqrt(abs(g[i]*g[j])))
      for p,q in zip(V,W):
       vals=[diff(p,q),diff(canon(p),canon(q)),hypot(*(abs(sum(d[i]*p[i][j]for i in I))for j in I))/(norm4(p)*hypot(*d))]
       for i,t in enumerate(vals):stats[i]=max(t,stats[i])
       cnt+=1
    for U in (0,.25):
     u=folded(r,b,e,.4,.8,U,True);v=folded(r,b,e,.4,.8,U)
     stats[3]=max(stats[3],max(abs(x[j]-y[j])for x,y in zip(u,v)for j in range(3)))
  print(n,cnt,*['%.8g'%x for x in stats])
  assert max(stats)<1e-6
if __name__=='__main__':test()
