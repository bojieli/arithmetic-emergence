import sys
sys.path.insert(0,'../../round281/exchange')
from panel import *
conj=lambda x:x.conjugate()
def inner(a,b):return sum(conj(x)*y for x,y in zip(a,b))
def length(x):return sqrt(inner(x,x).real)
idx=[(i,j)for i in range(4)for j in range(i,4)]
def unpack(v):
 T=[[0j]*4 for _ in range(4)]
 for (i,j),x in zip(idx,v):T[i][j]=T[j][i]=x if i==j else x/sqrt(2)
 return T
def rev(v):
 a=(v[0]-v[4]-v[7]-v[9])/2
 return (v[0]-a,-v[1],-v[2],-v[3],v[4]+a,v[5],v[6],v[7]+a,v[8],v[9]+a)
def vector(t,s):return tuple(u*s for u in t)
def full(r,p,q,e,a,b):
 x=mode(r,0,e,p,a);y=mul(mode(r,0,e,q,b),-1)
 t=plus(x,y);H=.8*e
 S,k,*_=kernel(r,0,e,x,y)
 g=K*e*e;J=1+K-g
 l,_,_=features(0,0,e,t[1:])
 f=shape(l)[2]**2/(1+shape(l)[0])
 met=[1]+[sqrt(f/8*(g+J*(1+2*cos(u)+2*cos(2*u))**2))for u in t[1:]]
 d=[m*n*H for m,n in zip(k,met)]
 L=dot(d[1:],d[1:])
 overlap=inner(cell(r,*q[:2])[1][0],cell(r,*p[:2])[1][0]) if r else 1
 out=[]
 for i,j in idx:
  v=S[i][j]*H**2/(met[i]*met[j])
  if i*j:v+=((L if i==j else 0)-d[i]*d[j])/4
  phase0=exp(.5j*t[0])if i==0<j else 1.
  out.append(v*phase0*(sqrt(2) if i!=j else 1)*triangle(t[1:])*overlap)
 return tuple(out),d[1:]
def pair_info(r,p,q,e):
 t=-mode(r,0,e,p)[0];s=-mode(r,0,e,q)[0]
 assert abs(t-s)<1e-10
 v={}
 for i in (1,-1):
  for j in (1,-1):v[i,j],d=full(r,p,q,e,i,j)
 # interpolate from the two temporal signs in each variable
 def inv(t):
  x=exp(-1j*t);y=exp(1j*t)
  return [{1:y/(y-x),-1:-x/(y-x)},{1:-1/(y-x),-1:1/(y-x)}]
 I=inv(t);J=inv(-s)
 F=[tuple(sum(I[a][i]*J[b][j]*z[k] for (i,j),z in v.items())for k in range(10))for a in range(2) for b in range(2)]
 return (t,sin(t)/t,2*cos(t),F,v[1,1]),d
def create(r,n,p,q):
 u=mul(plus(q,p,-1),.5)
 g=[0.,0.,0.];g[1 if abs(u[0])>1e-12 else 0]=.13
 i=plus(g,u);o=plus(g,u,-1)
 a,d=pair_info(r,p,q,1/n);b,h=pair_info(0,o,i,1/n)
 assert hypot(*plus(d,h,-1))<1e-12
 return (a,b),d
def force(F,x,y):
 xy=(x[0]*conj(y[0]),x[0]*conj(y[1]),x[1]*conj(y[0]),x[1]*conj(y[1]))
 return tuple(sum(a*b for a,b in zip(col,xy)) for col in zip(*F))
def coeff(F,R):return tuple(inner(R,z) for z in F)
def step(info,old,now,c,k):
 _,w,z,*_=info
 u,v=old;x,y=now
 # c = previous and k = current coefficients
 A=w*(z*x-u)+conj(c[2])*v+(conj(c[3])+conj(k[0]))*y
 B=w*(z*y-v)+c[1]*u+(c[3]+k[0])*x
 det=w*w-conj(k[1])*k[2]
 return ((w*A+conj(k[1])*B)/det,(w*B+k[2]*A)/det)
def flux(info,now,nxt,k):
 _,w,z,*_=info
 x,y=now;u,v=nxt
 return (-w*(conj(x)*u).imag+(u*(k[2]*conj(y)+k[3]*conj(v))).imag,
         -w*(conj(y)*v).imag-(conj(v)*(k[1]*x+k[3]*u)).imag)
def divergence(last,mid,nxt,d):
 a,b,c=map(unpack,(last,mid,nxt))
 return tuple((c[0][0]-b[0][0] if j==0 else b[0][j]-a[0][j])+1j*sum(q*b[i+1][j] for i,q in enumerate(d))for j in range(4))
def launch(info,d,phi,g):
 a,b=info
 now=[(1.,1.),(exp(1j*phi),1.)]
 old=[vector(x,exp(1j*t[0]))for x,t in zip(now,info)]
 U=vector(plus(a[4],b[4],exp(1j*phi)),g/dot(d,d))
 return old,now,U,U
def trajectory(info,d,phi,g,N,empty=False,oneway=False):
 L=dot(d,d)
 old,now,U0,U=launch(info,d,phi,g)
 if empty:U0=U=(0j,)*10
 for j in range(N+1):
  R0=vector(rev(U0),g);R=vector(rev(U),g)
  k=[coeff(t[3],R)for t in info];c=[coeff(t[3],R0)for t in info]
  nxt=[step(*x)for x in zip(info,old,now,c,k)]
  if oneway:nxt[1]=step(info[1],old[1],now[1],[0j]*4,[0j]*4)
  S=plus(*(force(t[3],(x[0],y[0]),(x[1],y[1]))for t,x,y in zip(info,now,nxt)))
  U1=tuple((2-L)*x-y+g*s for x,y,s in zip(U,U0,S))
  Q=[flux(*x)for x in zip(info,now,nxt,k)]
  q=-inner(rev(U),U1).imag
  yield old,now,nxt,U0,U,U1,Q,q,S
  old,now,U0,U=now,nxt,U,U1
def run(info,d,phi,g,N):
 C=T=con=0
 residual=[]
 for j,(old,now,nxt,u,v,w,Q,q,S)in enumerate(trajectory(info,d,phi,g,N)):
  x,y=Q
  totals=(sum(x),sum(y),x[0]+y[0]+q)
  def raw(a,b):return -info[0][1]*(conj(a[0][1])*b[0][1]).imag
  if not j:ref=totals;start=x[1];free=raw(now,nxt);amp=abs(now[0][1])**2
  if j and j<N:C=max(C,length(divergence(u,v,w,d)))
  con=max(con,*map(abs,plus(totals,ref,-1)))
  residual.append(S)
  if j>=2:T=max(T,length(divergence(*residual[-3:],d)))
 return (x[1]-start)/N,C,T,con,(raw(now,nxt)-free)/N,(abs(now[0][1])**2-amp)/N
