"""Independent checksum using ordinary Fourier quadrature, no eigensolves."""
from cmath import exp
from math import tau,cos
from itertools import product
from collections import Counter
steps=((1,0),(-1,0),(0,1),(0,-1))
def areas():
    counts=Counter()
    for path in product(steps,repeat=4):
        x=y=a=0
        for dx,dy in path:
            x+=dx;y+=dy;a+=x*dy
        if x==y==0:counts[a]+=1
    return counts
def matrix(r,x,y,commuting):
    # B shift, C clock or C=B^r.
    A=[[0j]*5 for _ in range(5)]
    for j in range(5):
        for d in (-1,1):
            A[j][(j+d)%5]+=exp(1j*d*x)
            if commuting:A[j][(j+r*d)%5]+=exp(1j*d*y)
            else:A[j][j]+=exp(1j*d*(y+tau*r*j/5))
    return A
def trace_moments(A):
    B=[[float(i==j)for j in range(5)]for i in range(5)]
    T=[]
    for n in range(5):
        B=[[sum(x*y for x,y in zip(row,col))for col in zip(*A)]for row in B]
        T.append(sum(B[j][j]for j in range(5))/5)
    return T
def avg(run,n,a=0,b=0):
    return sum(T[n-1]*exp(-1j*(a*x+b*y))for x,y,T in run)/len(run)
def measurement(q):
    # Local oriented neighbor experiment on one external counter array.
    out=[]
    for t in (1,2,3,4):
        def field(x,y,z):
            return int(x==1 and y==1 and z%5==t)
        def value(x,y,z):
            return 4*field(x,y,z)-sum(field(x+s,y,z)+field(x,y+s,z+q*s*x) for s in (-1,1))
        out.append(value(1,0,0))
    return out
if __name__=='__main__':
    assert areas()=={0:28,-1:4,1:4}
    print('four-step oriented areas',dict(areas()))
    for r in [1,2,-1,-2]:
        a=measurement(r)
        assert a==[-int(t==r%5)for t in (1,2,3,4)]
        print('oriented fixed-slot impulse',r,a)
        for ctrl in [False,True]:
            grid=[tau*j/11 for j in range(11)]
            run=[(x,y,trace_moments(matrix(r,x,y,ctrl)))for x,y in product(grid,repeat=2)]
            assert abs(avg(run,2)-4)<1e-12
            for n in range(1,6):
                for a,b in ((n,0),(0,n)):
                    assert abs(avg(run,n,a,b)-int(n==5))<1e-12
            val=avg(run,4)
            target=36 if ctrl else 28+8*cos(tau*r/5)
            assert abs(val-target)<1e-12
            print(r,'commuting'if ctrl else 'charged',round(val.real,9))
