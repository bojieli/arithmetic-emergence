"""Trilinear mixed second response of sqrt(-g) g^ij (Γ^r_is Γ^s_jr − Γ^r_ij Γ^s_rs)."""
from continuum import *
def trGamma(G):return tuple(sum(G[i][i][j]for i in I)for j in I)
def bil(A,B):
 # Derivative factors i²=-1 included.
 t=trGamma(B)
 return mtx(lambda i,j:dot(t,(a[i][j]for a in A))-sum(a[i][v]*B[v][j][r]for r,a in enumerate(A)for v in I))
def density(h):
 return mtx(lambda i,j:.5*tr(h)*eta[i][j]-s[i]*s[j]*h[i][j])
def pair(A,B):return add(bil(A,B),bil(B,A))
def flat(A,B):
 # Contract pair(A,B) with the Minkowski metric, exploiting symmetry.
 tA,tB=trGamma(A),trGamma(B)
 return sum(s[i]*sum(tA[r]*B[r][i][i]+tB[r]*a[i][i]-2*dot(a[i],(b[i][r]for b in B))for r,a in enumerate(A))for i in I)
def init(k,h):return h,density(h),gamma(k,h)
def lift(h,A):
 return tuple(mtx(lambda i,j:-s[r]*sum(h[r][u]*A[u][i][j]for u in I if h[r][u]!=0))for r in I)
def term(a,b,c):
 h,d,G=a;H,D,F=b;V,J,Y=c
 return contract(d,pair(F,Y))+flat(lift(h,F),Y)+flat(lift(h,Y),F)
def cubic(a,b,c):return term(a,b,c)+term(b,c,a)+term(c,a,b)
basis={(i,j):mtx(lambda a,b:float((a,b)==(i,j) or (a,b)==(j,i)))for i in I for j in range(i,4)}
def gravity(k,h,l,H,out):
 A=init(k,h);B=init(l,H)
 R={(i,j):(2 if i==j else 1)*cubic(A,B,init(mul(out,-1),v)) for (i,j),v in basis.items()}
 return mtx(lambda i,j:R[min(i,j),max(i,j)])
