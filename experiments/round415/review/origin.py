"""R415: origin dependence of the nested boost residual.

Shifting the spatial origin by a sends   Kx->Kx+aE, Kw->Kw+aE, J->J+a(Px-Pw).
In the continuum the identity {{Kx,Kw},Kx} = -Kw is exactly form covariant; the
residual therefore moves only through OTHER lattice symmetry defects:

  d(C+Kw)/da = {R,H} + [ {Px~ - Pw~, Kx} + E ],   R = {Kx,Kw}, Px~ = int p A.

This script measures the left side by finite differences and both right-hand
pieces directly.
"""
import numpy as np
W=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125.
D=[1,4,6,9,11,14,16]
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

R,h,box=8.,0.5,12.
N=int(np.ceil(box*R/h/10)*10)
x=(np.arange(N)-N//2)[:,None,None]*h; w=x.transpose(1,0,2); z=np.arange(5)[None,None,:]
X=x/R;Y=w/R;u=2*np.pi*z/5;v=2*np.pi*np.arange(N)[:,None,None]/5
A_=np.exp(-.5*((X-.51)**2+1.2*(Y-.67)**2)); B_=np.exp(-.5*(1.3*(X+.6)**2+(Y+.25)**2))
aa=u+1.5*X-.9*Y; bb=2*u-X+.7*Y
q=.25*A_*(np.cos(aa)*(1+.5*np.cos(v))-.31)+.19*B_*np.cos(bb)*(1+.18*np.sin(2*v))
p=.13*A_*(np.sin(aa)*(1+.5*np.cos(v))+.24)+.07*B_*np.sin(bb)*(1+.18*np.sin(2*v))
q-=q.mean(2,keepdims=True); p-=p.mean(2,keepdims=True)

dot=lambda a,b: np.sum(a*b)*h*h/5
bracket=lambda a,b: dot(a[0],b[1])-dot(a[1],b[0])
sym=lambda op,f,t: .5*(op(t*f)+t*op(f))
Gh=lambda f: G(f,h); F=q+.5*q*q
grad=lambda t: ((1+q)*sym(M,F,t)+sym(Gh,q,t), t*p)
def hess(t,k):
    dq,dp=k[1],-k[0]
    return (dq*sym(M,F,t)+(1+q)*sym(M,(1+q)*dq,t)+sym(Gh,dq,t), t*dp)
e=.5*(p*p+F*M(F)+q*Gh(q)); E=dot(e,1.); kw=dot(e,w)

def eps(a):
    Kg,Lg=grad(x+a),grad(w+a)
    g=tuple(A2-B2 for A2,B2 in zip(hess(x+a,Lg),hess(w+a,Kg)))
    return bracket(g,Kg)+kw+a*E
for a in (0.,1.,4.,16.,64.):
    print(f"  a={a:6g}  raw residual C+Kw = {eps(a):+.8e}")
num=(eps(1.)-eps(-1.))/2
print(f"\n  measured d(C+Kw)/da (central difference)      = {num:+.8e}")

Hg,Kg,Lg=grad(1.),grad(x),grad(w)
g=tuple(A2-B2 for A2,B2 in zip(hess(x,Lg),hess(w,Kg)))
g1=tuple(a1-b1+c1-d1 for a1,b1,c1,d1 in
         zip(hess(x,Hg),hess(w,Hg),hess(1.,Lg),hess(1.,Kg)))
t1=bracket(g,Hg); t2=bracket(g1,Kg)+E
print(f"  term 1  {{R,H}} = lattice dJ/dt                 = {t1:+.8e}")
print(f"  term 2  {{Px~-Pw~,Kx}} + E                      = {t2:+.8e}")
print(f"  sum                                           = {t1+t2:+.8e}")
print(f"  relative closure                              = {abs((t1+t2)/num-1):.3e}")
print("\n  for reference, the three published residuals at this state:")
print(f"    nested  |C+Kw|/|Kw| = {abs(eps(0.)/kw):.4e}")
print(f"    E = {E:.6e}   Kw = {kw:.6e}   so a shift of one box half-width")
print(f"    ({N*h/2:g}) changes the raw residual by {abs(num)*N*h/2:.3e}, i.e. by")
print(f"    {abs(num)*N*h/2/abs(kw):.3e} in normalized units, against the residual {abs(eps(0.)/kw):.3e}.")
