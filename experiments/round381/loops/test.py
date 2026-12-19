import numpy as np
from math import gcd,isqrt
from scipy.linalg import expm,norm
def comm(x,y):return x@y@np.linalg.inv(x)@np.linalg.inv(y)
# Identify exceptional loop orders by additive iterations. Independent trial division check.
N=1000
counts=[]
for n in range(2,N+1):
    a=np.arange(1,n)
    z=np.zeros_like(a)
    ret=0
    for b in range(1,n):
        z=(z+a)%n
        ret+=int(np.count_nonzero(z==0))
    assert ret==sum(gcd(i,n)-1 for i in range(1,n))
    assert (ret==0)==all(n%i for i in range(2,isqrt(n)+1))
    counts.append(int(ret==0))
    if n in (5,6,7,8,9,10,11,12,25,49):print(n,ret)
    if n in (10,100,1000):print('through',n,sum(counts))
# Actual path update, independent check of the reduction used above
for n in range(2,51):
 for a in range(1,n):
    for b in range(1,n):
        x,y,z=3,-2,1
        x+=a
        for _ in range(b):z=(z+x)%n;y+=1
        x-=a
        for _ in range(b):z=(z-x)%n;y-=1
        assert (x,y,z)==(3,-2,(1+a*b)%n)
I=np.eye(3)
A=np.outer(I[0],I[1]);B=np.outer(I[1],I[2])
L=A+A.T;M=np.outer(I[0],I[2]);M=M+M.T
def measure(a,b,t):
    x,y=expm(t*a),expm(t*b)
    c=comm(x,y)
    return norm(c-I),norm(comm(c,x)-I)
for label,x,y in [('arithmetic',A,B),('Galilean',A.T,np.outer(I[2],I[0])),('Lorentz',L,M)]:
 for t in [.1,.05,.025,.0125]:
    if label=="Galilean":assert measure(x,y,t)[0]<1e-14
    print(label,t,*measure(x,y,t))
