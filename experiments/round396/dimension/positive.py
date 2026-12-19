from fractions import Fraction as F
from math import comb
# Polynomials in x=cos k in increasing coefficient order.
T=[[1],[0,1]]
for j in range(2,17):
 t=[0]+[2*a for a in T[-1]]
 for i,a in enumerate(T[-2]):t[i]-=a
 T.append(t)
p=[78125]+[0]*16
for a,j in zip([73920,13860,-9240,-2464,2016,264,-231],[1,4,6,9,11,14,16]):
 for i,b in enumerate(T[j]):p[i]-=a*b
for _ in range(4):
 assert sum(p)==0
 p=[sum(p[:i+1]) for i in range(len(p)-1)]
print('quotient',p)
n=len(p)-1
def bound(a,b):
 c=[sum(p[j]*comb(j,k)*a**(j-k)*(b-a)**k for j in range(k,n+1)) for k in range(n+1)]
 B=[sum(c[k]*F(comb(j,k),comb(n,k)) for k in range(j+1)) for j in range(n+1)]
 if min(B)>0:return min(B),max(B),1
 assert b-a>F(1,2**24)
 x,y=bound(a,(a+b)/2),bound((a+b)/2,b)
 return min(x[0],y[0]),max(x[1],y[1]),x[2]+y[2]
print('Bernstein bounds and intervals',bound(F(-1),F(1)))
