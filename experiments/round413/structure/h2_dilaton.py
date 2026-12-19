# H2 checks C6, C8: dilatation identity with the model's own potential; no scalar gap at finite lattice spacing.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
n=5
cell=np.indices((n,)*4).reshape(4,-1)
def idx(a,s):
    c=cell.copy();c[a]+=s
    if a==1:c[3]+=cell[0]*s
    return np.ravel_multi_index(c%n,(n,)*4)
N=n**4
sh=[idx(a,s) for a in range(3) for s in (-1,1)]
m0=lambda q:sum(q-q[...,i] for i in sh)/8
avg=lambda q:q.mean(-1)
V=lambda X:avg(X*X*m0(X*X))/8
grad=lambda X:X*m0(X*X)/2          # gradient in the averaged inner product
rng=np.random.default_rng(413)
# --- C6a Euler identity and homogeneity, flat direction
X=rng.normal(size=N)+1
print('C6 Euler <X gradV> - 4V =',avg(X*grad(X))-4*V(X),'; V(2X)/V(X) =',V(2*X)/V(X))
eps=1e-6;d=rng.normal(size=N)
print('C6 gradient check (finite difference):',(V(X+eps*d)-V(X-eps*d))/(2*eps)-avg(grad(X)*d))
sig=rng.choice([-1.,1.],size=N)
print('C6 flat directions: V(c*signs)=',V(1.7*sig),' gradV max',abs(grad(1.7*sig)).max())
# Hessian at X=c: c^2 M0 ; number of zero modes = 1 (dilaton) for the uniform vacuum
P=np.zeros((N,N))
for i in sh:P[np.arange(N),i]+=1
M0=(6*np.eye(N)-P)/8
ev=np.linalg.eigvalsh(M0)
print('C6 zero modes of the vacuum Hessian (X=1):',(ev<1e-12).sum(),' next eigenvalue',ev[1])
# --- C6b pointwise on-shell dilatation identity:  d/dt[x.j - <X X_t>] = e - div_j( x_i Pi_ij + <X d_j X> )
# random jet at a point x: X, X_t, dX (3), dX_t (3), ddX (3x3 symmetric);  X_tt = lap X - gradV
worst=0
for trial in range(20):
    x=rng.normal(size=3)
    X=1+.5*rng.normal(size=N);Xt=rng.normal(size=N)
    dX=rng.normal(size=(3,N));dXt=rng.normal(size=(3,N))
    A=rng.normal(size=(3,3,N));ddX=A+A.transpose(1,0,2)
    lap=ddX[0,0]+ddX[1,1]+ddX[2,2]
    g=grad(X);Xtt=lap-g
    # left side: time derivative of d = x_i j_i - <X X_t>,  j_i = -<X_t d_i X>
    djdt=np.array([-avg(Xtt*dX[i])-avg(Xt*dXt[i]) for i in range(3)])
    lhs=x@djdt-avg(Xt*Xt)-avg(X*Xtt)
    e=avg(Xt*Xt)/2+sum(avg(dX[i]**2) for i in range(3))/2+V(X)
    # Pi_ij = <d_iX d_jX> + delta_ij[(X_t^2-|dX|^2)/2 - V]
    S=avg(Xt*Xt)/2-sum(avg(dX[i]**2) for i in range(3))/2-V(X)
    trPi=sum(avg(dX[i]**2) for i in range(3))+3*S
    # d_j Pi_ij = <d_j d_i X d_j X> + <d_i X lap X> + d_i S ,  d_i S = <X_t d_i X_t> - <d_j X d_i d_j X> - <gradV d_i X>
    divPi=np.array([sum(avg(ddX[j,i]*dX[j]) for j in range(3))+avg(dX[i]*lap)+avg(Xt*dXt[i])-sum(avg(dX[j]*ddX[i,j]) for j in range(3))-avg(g*dX[i]) for i in range(3)])
    div=trPi+x@divPi+sum(avg(dX[j]**2) for j in range(3))+avg(X*lap)
    worst=max(worst,abs(lhs-(e-div)))
print('C6 max |d/dt(x.j-<X X_t>) - e + div(x_i Pi_ij + <X d_j X>)| over 20 random jets:',worst)
# --- C8 finite lattice spacing: full microscopic lattice, periodic L^3 x 5, h=1
wts=np.array([73920,13860,-9240,-2464,2016,264,-231]);lens=np.array([1,4,6,9,11,14,16])
L=10   # dense diagonalization of all 5000 modes; shifts longer than L wrap, the Bloch formulas below account for it
g4=np.indices((L,L,L,n)).reshape(4,-1);NL=g4.shape[1]
def lidx(a,s):
    c=g4.copy();c[a]+=s
    if a==1:c[3]+=g4[0]*s
    return np.ravel_multi_index((c[0]%L,c[1]%L,c[2]%L,c[3]%n),(L,L,L,n))
I=sp.identity(NL,format='csr');rows=np.arange(NL)
def Pm(p):return sp.csr_matrix((np.ones(NL),(rows,p)),shape=(NL,NL))
Mh=sp.csr_matrix((NL,NL));Gh=sp.csr_matrix((NL,NL))
for a in range(3):
    for s in (1,-1):
        for l,wt in zip(lens,wts):Mh=Mh+wt/625000*(I-Pm(lidx(a,s*l)))
        Gh=Gh+(16*(I-Pm(lidx(a,5*s)))-(I-Pm(lidx(a,10*s))))/300
one=np.ones(NL)
F=lambda Q:Q+Q*Q/2
def energy(Q):return (F(Q)@(Mh@F(Q))+Q@(Gh@Q))/2
def force(Q):return -(1+Q)*(Mh@F(Q))-Gh@Q
for S in (-.5,0.,.7,3.):
    print('C8 uniform Q=%.1f: energy %.3e  max|force| %.3e'%(S,energy(S*one),abs(force(S*one)).max()))
def Gk(k):return sum(16*2*(1-np.cos(5*ka))-2*(1-np.cos(10*ka)) for ka in k)/300
def Mk(k):return sum(wt*2*(1-np.cos(l*ka)) for ka in k for l,wt in zip(lens,wts))/625000
for c in (1.,1.7):
    ev=np.linalg.eigvalsh((Gh+c*c*Mh).toarray())
    k1=2*np.pi/L
    pred=sorted([0]+[Gk((k1,0,0))+c*c*Mk((k1,0,0))]*6)
    print('C8 Hessian at X=%.1f on L=%d (h=1): lowest eigenvalues'%(c,L),np.round(ev[:8],10))
    print('     Bloch prediction G_h(k)+c^2 M_h(k) for the uniform-cell mode at k=2pi/L: %.10f ; nearest eigenvalue differs by %.2e, multiplicity %d (expected 6) ; M_h/G_h there = %.3e'%(pred[1],abs(ev-pred[1]).min(),(abs(ev-pred[1])<1e-9).sum(),Mk((k1,0,0))/Gk((k1,0,0))))
    print('     number of eigenvalues below 1e-9: %d'%(ev<1e-9).sum())
print('C8 uniform-cell (dilaton) branch, k along x, lattice units h=1, c=1:')
print('     k        G_h(k)/k^2     M_h(k)/k^8       M_h/G_h       omega^2/k^2')
for k in (0.4,0.2,0.1,0.05,0.025,0.0125):
    kk=(k,0,0);print('  %8.4f  %.10f  %.6e  %.6e  %.10f'%(k,Gk(kk)/k**2,Mk(kk)/k**8,Mk(kk)/Gk(kk),(Gk(kk)+Mk(kk))/k**2))
print('C8 fixed physical wavenumber q=1 (k = q h), G scaled by 1/h^2: omega^2 = G_h(qh)/h^2 + M_h(qh)')
for h in (1,.5,.25,.125):
    kk=(h,0,0);print('  h=%.3f  omega^2 = %.10f   M part = %.3e'%(h,Gk(kk)/h**2+Mk(kk),Mk(kk)))
# static response of the lattice to a point source: tail of the lattice Green function of G_h + M_h (c=1), L=20 too small for a
# clean 1/r; instead report the small-k expansion which controls the far field: 1/(G+M) = k^-2 (1 + a k^4 + ...) (no mass term)
for k in (0.2,0.1,0.05):
    kk=(k,0,0);print('C8 k^2/(G_h+M_h) at k=%.2f : %.10f'%(k,k*k/(Gk(kk)+Mk(kk))))
