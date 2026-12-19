from layer import *
from fractions import Fraction as F
from itertools import permutations
def tensor(j,r):
    # actual stiffness in units 1/400
    x=np.rint(np.column_stack([T[np.roll(q,-u),j] for u in r])*400).astype(int).tolist()
    m=len(q)
    R=[F(1,sum(a))for a in x]
    w=sum(R)
    U=[sum(a[i]*t for a,t in zip(x,R))for i in range(3)]
    K=[[sum((a[i] if i==l else 0)-a[i]*a[l]*t for a,t in zip(x,R))+U[i]*U[l]/w for l in range(3)]for i in range(3)]
    return np.array(K,dtype=object)/(400*m)
def det(p):
    a,b,c=p
    return a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0])
def rates(j,r):
    K=tensor(j,r)
    trace=np.trace(K)
    s=sum(K[i,i]*K[i-1,i-1]-K[i,i-1]**2 for i in range(3))
    return 3*det(K)/s,trace/3
for r,a,b in [((0,1,2),34,84),((0,2,4),28,110),((0,0,125),80,67)]:
    hi=rates(a,r)[1];lo=rates(b,r)[0]
    assert lo>hi
    gap=lo-hi
    mu=mass[-1]
    # N=125, D=28 real eigenvalues in two blocks
    m=np.sqrt(.00216/56)*float(gap)
    print(r,a,b,'upper lower, absolute and relative speed gap, stiffness gap, bound max stiffness separation from neutral',float(hi),float(lo),float(lo)**.5-float(hi)**.5,(float(lo/hi)**.5-1),float(gap),m)
    H0=F(5,1)/sum(F(400,i*i)for i in [9,13,18,22,29])
    A0=sum(F(i*i,2000)for i in [9,13,18,22,29])
    # allow a contamination fraction replaced by any other orientation or phase pattern with local K in [H,A].
    def ok(f):
        return 1/((1-f)/lo+f/H0)>((1-f)*hi+f*A0)
    left=0;right=1000000
    while right-left>1:
        j=(left+right)//2
        if ok(F(j,1000000)):left=j
        else:right=j
    print('certified contamination fraction, lower bound relative branch lag or excess',left/1e6,np.sqrt(1+m/float(A0))-1)
    for j in [a,b]:
        assert abs(np.array(tensor(j,r),float)-layer(r)[j]).max()<1e-11
