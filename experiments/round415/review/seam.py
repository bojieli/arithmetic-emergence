"""R415: isolate the periodic-cut (seam) contribution to the nested boost residual
and measure its spacing law.

The lattice position array x_i=(i-N/2)h is a sawtooth: single valued but
discontinuous across the cut.  [M,x] and [G,x] therefore acquire a spike of size
~L/h^2 on a strip of stencil width (<=16h) at the cut.  Here we zero the field on
that strip (where it is ~1e-8 of its peak, so the physics is untouched at the
1e-16 level) and read the difference off against spacing.
"""
import numpy as np, sys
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

def run(R,h,box,mask_w=0):
    N=int(np.ceil(box*R/h/10)*10)
    x=(np.arange(N)-N//2)[:,None,None]*h; w=x.transpose(1,0,2)
    z=np.arange(5)[None,None,:]
    X=x/R;Y=w/R;u=2*np.pi*z/5;v=2*np.pi*np.arange(N)[:,None,None]/5
    A=np.exp(-.5*((X-.51)**2+1.2*(Y-.67)**2)); B=np.exp(-.5*(1.3*(X+.6)**2+(Y+.25)**2))
    a=u+1.5*X-.9*Y; b=2*u-X+.7*Y
    q=.25*A*(np.cos(a)*(1+.5*np.cos(v))-.31)+.19*B*np.cos(b)*(1+.18*np.sin(2*v))
    p=.13*A*(np.sin(a)*(1+.5*np.cos(v))+.24)+.07*B*np.sin(b)*(1+.18*np.sin(2*v))
    q-=q.mean(2,keepdims=True); p-=p.mean(2,keepdims=True)
    if mask_w:
        idx=np.arange(N); m1=((idx<mask_w)|(idx>=N-mask_w))
        m=~(m1[:,None]|m1[None,:]); q=q*m[:,:,None]; p=p*m[:,:,None]
    dot=lambda A_,B_: np.sum(A_*B_)*h*h/5
    bracket=lambda A_,B_: dot(A_[0],B_[1])-dot(A_[1],B_[0])
    sym=lambda op,f,t: .5*(op(t*f)+t*op(f))
    Gh=lambda f: G(f,h); F=q+.5*q*q
    grad=lambda t: ((1+q)*sym(M,F,t)+sym(Gh,q,t), t*p)
    def hess(t,k):
        dq,dp=k[1],-k[0]
        return (dq*sym(M,F,t)+(1+q)*sym(M,(1+q)*dq,t)+sym(Gh,dq,t), t*dp)
    Hg,Kg,Lg=grad(1.),grad(x),grad(w)
    e=.5*(p*p+F*M(F)+q*Gh(q)); E=dot(e,1.); kw=dot(e,w)
    g=tuple(A_-B_ for A_,B_ in zip(hess(x,Lg),hess(w,Kg)))
    nested=bracket(g,Kg)+kw
    dJdt=bracket(g,Hg)                     # {{Kx,Kw},H} = lattice dJ/dt
    return dict(N=N,E=E,kw=kw,nested=nested,res=abs(nested/kw),dJdt=dJdt)

R=8.; box=12.
print(f"R={R} box={box}R  seam strip masked = 20 sites (stencil reach is 16)")
print(f"{'h':>8} {'N':>6} {'|C+Kw|/Kw':>12} {'raw C+Kw':>14} {'seam part':>14} {'seam*h^3':>12}")
rows=[]
for h in (1/2,1/4,1/8,1/16):
    a=run(R,h,box); b=run(R,h,box,mask_w=20)
    seam=a['nested']-b['nested']
    print(f"{h:8.4f} {a['N']:6d} {a['res']:12.4e} {a['nested']:+14.6e} {seam:+14.6e} {seam*h**3:12.4e}")
    rows.append((h,seam))
hs=np.array([r[0] for r in rows]); ss=np.abs([r[1] for r in rows])
print("  seam-part exponent (fit log|seam| vs log h):",round(np.polyfit(np.log(hs),np.log(ss),1)[0],3))

print("\n== same, with the cut deliberately closer to the field (box = 8R) ==")
print(f"{'h':>8} {'N':>6} {'|C+Kw|/Kw':>12} {'raw C+Kw':>14} {'seam part':>14} {'seam*h^3':>12}")
rows=[]
for h in (1/2,1/4,1/8,1/16):
    a=run(R,h,8.); b=run(R,h,8.,mask_w=20)
    seam=a['nested']-b['nested']
    print(f"{h:8.4f} {a['N']:6d} {a['res']:12.4e} {a['nested']:+14.6e} {seam:+14.6e} {seam*h**3:12.4e}")
    rows.append((h,seam))
hs=np.array([r[0] for r in rows]); ss=np.abs([r[1] for r in rows])
print("  seam-part exponent:",round(np.polyfit(np.log(hs),np.log(ss),1)[0],3))

print("\n== the origin-shift slope equals the lattice dJ/dt ==")
a=run(R,0.5,12.)
print(f"   {{{{Kx,Kw}},H}} = lattice dJ/dt = {a['dJdt']:+.6e}")
print("   (compare d(raw nested)/d(origin shift) measured in brackets.py)")
