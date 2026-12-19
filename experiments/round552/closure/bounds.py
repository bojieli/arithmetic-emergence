from pathlib import Path
exec(Path('cuts.py').read_text().split('e,U=np.linalg.eigh')[0])
from scipy.linalg import expm
I=np.eye(N)
X,Y,W=hops
def rightmat(t):return I[t]
def project(s):
    q=np.arange(N)
    P=0.
    for k in range(5):
        P=P+I[q]/5
        q=s[q]
    assert np.array_equal(q,np.arange(N))
    return P
J=np.ones((N,N))/N
P=project(X)
C=project(W)
A=rightmat(Y)-rightmat(Y).T
print('M commutator max entry at non-normal and normal quotient',abs(M@P-P@M).max(),abs(M@C-C@M).max())
def norm(x):return np.sqrt(np.mean(x*x))
rng=np.random.default_rng(552)
f=P@rng.normal(size=N);f-=f.mean();f/=norm(f)
for slope in (1,.5):
    print('rotation exponent',slope)
    print('Lambda max left-equivariance defect normal rotation defect product leak quadratic force leak full force energy')
    for L in (100,1000,10000,100000):
        R=expm(A/L**slope)
        Q=R@P@R.T
        D=I-Q
        M1=I-J+L*D
        v=R@f
        q=v*v
        b=M1@q+2*v*(M1@v)
        x=1+v
        accel=.5*x*(M1@(x*x))
        ene=np.mean(x*x*(M1@(x*x)))/8
        err=max(abs(Q[l]-Q[:,np.argsort(l)]).max() for l in [left(1,0,0,0),left(0,1,0,0),left(0,0,0,1)])
        g=abs(R@C@R.T-C).max()
        print(L,*['%.8g'%x for x in (err,g,norm(D@q),norm(D@b),norm(accel),ene)])
        assert err<1e-12 and g<1e-12
        assert norm(D@q)>1.e-7
        assert np.isclose(norm(D@b),(L+3)*norm(D@q))
        assert M1.max()>0 and (M1-np.diag(np.diag(M1))).max()>0
