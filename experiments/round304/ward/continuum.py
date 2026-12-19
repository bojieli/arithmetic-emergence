"""Covariant momenta and metric fields. Sources are contravariant densities."""
from math import sqrt,hypot
from itertools import product
I=range(4);s=(-1,1,1,1)
def mtx(f):return tuple(tuple(f(i,j)for j in I)for i in I)
eta=mtx(lambda i,j:s[i]*(i==j))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def lor(x,y):return sum(a*b*z for a,b,z in zip(x,y,s))
def plus(x,y,c=1):return tuple(a+c*b for a,b in zip(x,y))
def mul(x,z):return tuple(a*z for a in x)
def length(x):return hypot(*(abs(t)for t in x))
def size(H):return length(t for row in H for t in row)
def normdiff(P,Q):return size(add(P,Q,-1))
def add(H,G,t=1):return tuple(plus(a,b,t)for a,b in zip(H,G))
def scale(H,t):return tuple(mul(a,t)for a in H)
def tr(H):return sum(H[i][i]*s[i]for i in I)
def contract(A,B):return sum(dot(x,y)for x,y in zip(A,B))
def div(k,H):return tuple(dot(k,row)for row in H)
def raised(k):return tuple(a*z for a,z in zip(k,s))
def vertex(p,q,m2):
 v=lor(p,q)+m2
 return mtx(lambda i,j:.5*(s[i]*s[j]*(p[i]*q[j]+q[i]*p[j])-eta[i][j]*v))
def field(P,den):
 t=tr(P)
 return mtx(lambda i,j:(P[i][j]*s[i]*s[j]-.5*t*eta[i][j])/den)
def scalarcontact(p,q,m2,h):
 # Differentiate sqrt(-g) [g^{-1} X g^{-1} − g^{-1}(tr_g X + m²)/2].
 H=mtx(lambda i,j:s[i]*s[j]*h[i][j])
 v=lor(p,q)+m2
 u=dot(p,div(q,H));A=vertex(p,q,m2)
 a,b=div(p,H),div(q,H);x,y=raised(p),raised(q)
 return mtx(lambda i,j:.5*(tr(h)*A[i][j]+v*H[i][j]+eta[i][j]*u
                       -a[i]*y[j]-y[i]*a[j]-b[i]*x[j]-x[i]*b[j]))
def gamma(k,h):
 # Remove the common i from each derivative.
 return tuple(mtx(lambda i,j:.5*s[r]*(k[i]*h[r][j]+k[j]*h[r][i]-k[r]*h[i][j]))for r in I)
def gamma2(h,G):
 return tuple(mtx(lambda i,j:-s[r]*sum(h[r][u]*G[u][i][j]for u in I))for r in I)
def conng(G,T):
 # contraction Gamma^r_mn T^mn
 return tuple(contract(a,T)for a in G)
def einstein_cross(k,h,l,b,out=None):
 # Direct curvature expansion for continuum check, independent of action derivative.
 if out is None:out=plus(k,l)
 A=gamma(k,h);B=gamma(l,b)
 C=tuple(add(u,v)for u,v in zip(gamma2(h,B),gamma2(b,A)))
 def deriv(G,k):
  return mtx(lambda a,b:sum(-k[r]*G[r][a][b]+k[b]*G[r][r][a]for r in I))
 def prod(G,T):
  return mtx(lambda i,j:sum(-G[r][r][v]*T[v][i][j]+G[r][j][v]*T[v][r][i]for r in I for v in I))
 def make(R):return add(R,eta,-.5*tr(R))
 RA,RB=deriv(A,k),deriv(B,l)
 RC=add(deriv(C,out),add(prod(A,B),prod(B,A)))
 def boost(X):return mtx(lambda i,j:s[i]*s[j]*X[i][j])
 def shift(h,R):
  P=boost(make(R));H=boost(h)
  return mtx(lambda i,j:.5*tr(h)*P[i][j]-.5*H[i][j]*tr(R)+.5*eta[i][j]*contract(H,R)
            -sum(s[i]*h[i][a]*P[a][j]+s[j]*h[j][a]*P[i][a]for a in I))
 return scale(add(boost(make(RC)),add(shift(h,RB),shift(b,RA))),-2)
def cross(a,b):
 return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2]for i in range(3))
def tt(k,pol):
 n=mul(k[1:],1/length(k[1:]))
 a=cross(n,(1,0,0));a=mul(a,1/length(a));b=cross(n,a)
 a,b=(0,*a),(0,*b)
 return mtx(lambda i,j:(a[i]*b[j]+b[i]*a[j] if pol else a[i]*a[j]-b[i]*b[j])/sqrt(2))
