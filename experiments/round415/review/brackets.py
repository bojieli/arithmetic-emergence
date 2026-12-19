"""R415: what does |(C+Kw)/Kw0| actually test?

Re-implements the R398 generators (refine.py / ops.cu, verified equal to 1.2e-14
there) on a small CPU lattice and answers three questions numerically:
  A. which Poincare identity each of the three diagnostics is,
  B. how the nested-boost residual behaves under a shift of the spatial ORIGIN
     with the periodic cut held fixed (pure algebra test), and
  C. how it behaves when the CUT is moved through the field at fixed origin
     (pure seam test), by rolling the state by multiples of 5 sites, which is an
     exact symmetry of H, P and J.
Usage: python3 brackets.py [R] [h] [box]
"""
import numpy as np, sys
W=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125.
D=[1,4,6,9,11,14,16]

R   = float(sys.argv[1]) if len(sys.argv)>1 else 8.
h   = float(sys.argv[2]) if len(sys.argv)>2 else .5
box = float(sys.argv[3]) if len(sys.argv)>3 else 12.
N=int(np.ceil(box*R/h/10)*10)

def profile(N,h,R,seed=0,shift=0):
    x=(np.arange(N)-N//2)[:,None,None]*h; w=x.transpose(1,0,2)
    z=np.arange(5)[None,None,:]
    X=x/R;Y=w/R;u=2*np.pi*z/5;v=2*np.pi*np.arange(N)[:,None,None]/5
    A=np.exp(-.5*((X-.51)**2+1.2*(Y-.67)**2)); B=np.exp(-.5*(1.3*(X+.6)**2+(Y+.25)**2))
    a=u+1.5*X-.9*Y+seed*.37; b=2*u-X+.7*Y+seed*.4
    q=.25*A*(np.cos(a)*(1+.5*np.cos(v))-.31)+.19*B*np.cos(b)*(1+.18*np.sin(2*v))
    p=.13*A*(np.sin(a)*(1+.5*np.cos(v))+.24)+.07*B*np.sin(b)*(1+.18*np.sin(2*v))
    q-=q.mean(2,keepdims=True); p-=p.mean(2,keepdims=True)
    if shift: q=np.roll(q,shift,0); p=np.roll(p,shift,0)   # multiple of 5 -> exact symmetry
    return q,p

def M(f):
    out=6*f
    for j,c in zip(D,W):
        for s in (j,-j): out-=c*(np.roll(f,s,0)+np.roll(f,s,1))
    for i in range(5):
        t=f[i::5]; out[i::5]-=np.roll(t,i,2)+np.roll(t,-i,2)
    return out/8
def G(f,h):
    out=0
    for axis in (0,1):
        t=2*f-np.roll(f,5,axis)-np.roll(f,-5,axis)
        out=out+t/25+(2*t-np.roll(t,5,axis)-np.roll(t,-5,axis))/300
    return out/h**2

def analyse(q,p,h,ax,wx,tag):
    dot=lambda a,b: np.sum(a*b)*h*h/5
    bracket=lambda A,B: dot(A[0],B[1])-dot(A[1],B[0])
    sym=lambda op,f,t: .5*(op(t*f)+t*op(f))
    act=M; Gh=lambda f: G(f,h)
    F=q+.5*q*q
    def grad(t):  return ((1+q)*sym(act,F,t)+sym(Gh,q,t), t*p)
    def hess(t,k):
        dq,dp=k[1],-k[0]
        return (dq*sym(act,F,t)+(1+q)*sym(act,(1+q)*dq,t)+sym(Gh,dq,t), t*dp)
    Hg,Kg,Lg=grad(1.),grad(ax),grad(wx)
    # spectral momentum / angular momentum, exactly as gpu.py
    nf=N//5; k=2j*np.pi*np.fft.fftfreq(nf,5*h)
    def deriv(f,i):
        v=f.reshape((nf,5,N,5) if i==0 else (N,nf,5,5))
        kk=k.reshape((nf,1,1,1) if i==0 else (1,nf,1,1))
        return np.fft.ifft(np.fft.fft(v,axis=i)*kk,axis=i).real.reshape(f.shape)
    P=(deriv(p,0),-deriv(q,0)); Q=(deriv(p,1),-deriv(q,1))
    J=(wx*P[0]-ax*Q[0], wx*P[1]-ax*Q[1])
    e=.5*(p*p+F*act(F)+q*Gh(q))
    E=dot(e,1.); kw=dot(e,wx); kx=dot(e,ax)
    px=dot(p,P[1]); pw=dot(p,Q[1]); j=dot(p,J[1])
    g=tuple(a-b for a,b in zip(hess(ax,Lg),hess(wx,Kg)))
    nested=bracket(g,Kg)+kw
    rot=bracket(Kg,Lg)-j; mom=bracket(Kg,Hg)-px
    # auxiliary identities that control the origin dependence
    aux_px=bracket(Kg,P)-E     # {Kx,Px} = E
    aux_pw=bracket(Kg,Q)       # {Kx,Pw} = 0
    print(f"  {tag:<22} E={E:+.6e} Kw={kw:+.6e} Kx={kx:+.6e} Px={px:+.4e} J={j:+.4e}")
    print(f"  {'':22} nested |C+Kw|/|Kw0| = {abs(nested/kw):.4e}   raw {nested:+.4e}")
    print(f"  {'':22} rotation            = {abs(rot/j):.4e}")
    print(f"  {'':22} momentum            = {abs(mom/px):.4e}")
    print(f"  {'':22} aux {{Kx,Px}}-E / E   = {abs(aux_px/E):.4e}   {{Kx,Pw}}/E = {abs(aux_pw/E):.4e}")
    return dict(E=E,kw=kw,nested=nested,rot=rot,mom=mom,j=j,px=px)

print(f"lattice N={N}  h={h}  R={R}  box={box}R  physical width {N*h:g}")
x0=(np.arange(N)-N//2)[:,None,None]*h; w0=x0.transpose(1,0,2)
q,p=profile(N,h,R)

print("\n== A. the three diagnostics at the reference origin and cut ==")
base=analyse(q,p,h,x0,w0,"origin 0, cut at +-L/2")

print("\n== B. shift of the spatial ORIGIN, cut unchanged (pure algebra test) ==")
print("   if the identity is form-covariant the residual moves only through lattice defects")
for a in (0., 1., 4., 16., 64.):
    r=analyse(q,p,h,x0+a,w0+a,f"origin shift a={a:g}")

print("\n== C. move the CUT through the field at fixed origin (seam test) ==")
print("   rolling by a multiple of 5 sites is an exact symmetry of H, P, J")
for s in (0, 5*int(0.5*R/h/5+1), 5*int(2*R/h/5), 5*int(N//10//5)*5):
    q2,p2=profile(N,h,R,shift=s)
    analyse(q2,p2,h,x0,w0,f"state rolled {s} sites")
