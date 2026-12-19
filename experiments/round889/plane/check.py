from score import *
sys.path.insert(0,'../../round830/planar')
from grid import solve
for loop in [True,False]:
    a=draw(8,0,loop)
    z=tensor(a)
    A,G,S=solve(8,a.transpose(0,2,1).ravel())
    print('max diff',loop,abs(mat(z)-A).max())
    assert abs(mat(z)-A).max()<1e-8
# Bound from transverse compatibility using spectral transverse averaging
F=c**2/b-1
w,u=np.linalg.eigh(P)
z=(u.T@F)**2/N
def lower(n):
    # axial angle integrated after averaging over independent lines and transverse Fourier modes
    t=(np.arange(n)+.5)*np.pi/n
    lam=2-2*np.cos(t)
    val=(1-np.sqrt(lam/(lam+4))) @ ((1-w[:-1]**2)/(1+w[:-1]**2-2*w[:-1]*np.cos(t[:,None])) @ z[:-1])
    return c**2+T.min()*val/n
print('curl lower',c**2+T.min()*np.mean(F**2)/4,'spectral lower',lower(8192))
R=T[moves[0]]
def diag(r):
    u=T
    v=T[moves[:,r]]
    m=(u*v/(u+v)).mean(0)
    a=(u/(u+v)).mean(0)
    t=1/(1/(u+v)).mean(0)
    return mat(np.column_stack([m+t*a*a,-m+t*a*(1-a),m+t*(1-a)**2]))
maxr=np.argmax([np.ptp(np.trace(diag(r),axis1=1,axis2=2))for r in range(N)])
for r in [0,maxr,1]:
    A=diag(r)
    print('right shift',r,'uniform tensor',A.mean(0),'speed ranges',np.min(np.sqrt(np.linalg.eigvalsh(A)),axis=0),np.max(np.sqrt(np.linalg.eigvalsh(A)),axis=0),'label 0 and 5 tensors',A[[0,5]],'branch stats',branches(A))
