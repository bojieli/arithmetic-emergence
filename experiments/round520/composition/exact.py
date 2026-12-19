from fractions import Fraction as F
from math import comb
def moment(n):
    return F(sum(comb(n,j) for j in range(n+1) if (n-2*j)%5==0),2**n)
def coeff(poly):
    N=len(poly)-1
    g=[sum(F(poly[t])*comb(t,j) for t in range(j,N+1)) for j in range(N+1)]
    h=[(i+1)*g[i+1] for i in range(N)]
    return [sum(a*b*(moment(i+j)-moment(i)*moment(j))/4 for i,a in enumerate(h) for j,b in enumerate(g) if i+j==n) for n in range(0,2*N,2)]
for n in range(2,21,2):
    a=coeff([-F(1,n)]+[0]*(n-1)+[F(1,n)])
    assert a[1]==F(n-1,8) and a[-1]>0
    print(n,'A²',a[1],'highest even',2*n-2,a[-1])
v=[-F(1,2)-F(1,64),0,F(1,2)+F(3,64),0,-F(3,64),0,F(1,64)]
print('fstar',*[str(i) for i in coeff(v)])
