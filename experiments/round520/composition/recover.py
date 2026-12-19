from graph import *
from numpy.polynomial.legendre import leggauss
# local edge prototype V=(f_i-f_j)^2/16
def E(a,kind):
    u=(a*a-1)/2
    if kind=='orig':return u,a
    if kind=='f4':return (a**4-1)/4,a**3
    if kind=='fstar':return u+u**3/8,a*(1+3*u**2/8)
def oracle(values,kind):
    i=np.asarray(values)
    f=lambda a:E(a,kind)
    total=0
    for j in [i[...,k] for k in (X,Y,W)]:
        a,b=f(i),f(j)
        total+=np.sum((a[0]-b[0])*(a[1]-b[1]),axis=-1)/8
    return total/N
def S(a,kind):
    a=np.asarray(a)
    if kind=='six':return 3*a**5/64
    if kind=='eight':return (a*a/2+a**6/4)*a/8
    B=np.zeros(a.shape+(N,))
    B[...,0]=a
    return N*oracle(B,kind)/6
def recover(a,kind):
    z,w=leggauss(8)
    aw=abs(a)
    val=aw/2*(w@S(aw*(z+1)/2,kind))
    return np.sqrt(max(16*val,0.))
test=rng.uniform(-1.6,1.6,N)
for kind in ['orig','f4','fstar','six','eight']:
    f=np.array([recover(a,kind) for a in test])
    df=8*S(test,kind)/f
    pred=sum(np.sum((f-f[g])*(df-df[g])) for g in (X,Y,W))/(8*N)
    if kind in ('orig','f4','fstar'):
        ref=oracle(test,kind)
        err=max(abs(f-(E(test,kind)[0]-E(0,kind)[0])))
        print(kind,'f err',err,'mean err',abs(ref-pred))
        assert err<1.e-11 and abs(ref-pred)<1.e-10
    else:
        def edge(a,b):
            v=(a*a-b*b)/2
            if kind=='six':return v*(3*a*a+b*b)*a/32
            return (v+2*v**3)*a/8
        ref=sum(np.sum(edge(test,test[g])+edge(test[g],test)) for g in (X,Y,W))/N
        print(kind,'mean err',abs(ref-pred),'reference',ref)
        assert abs(ref-pred)>1e-5
print('strict onsite pin: A, minimum two-polarity energy along uniform ray, off-vacuum source order')
for a in [1/4,1/8,1/16,1/32,1/64]:
    x=1+a*test
    print(a,min(((1+s*a)**2-1)**4 for s in (-1,1)),max(abs(8*x*(x*x-1)**3)))
