"""Local moment obstruction and two-scalar controls. Python 3.9+, standard library."""
import cmath, json, math
from pathlib import Path
if not __debug__:
    raise RuntimeError("enable assertions")
a=.25  # speed times time step
zero=(0,0,0)
basis=[(1,0,0),(0,1,0),(0,0,1)]

def plus(x,y,b=1):return tuple(u+b*v for u,v in zip(x,y))
def scale(b,x):return tuple(b*u for u in x)
def dot(x,y):return sum(u.conjugate()*v for u,v in zip(x,y))
def norm(x):return math.sqrt(dot(x,x).real)
def unit(x):return scale(1/norm(x),x)
def cross(x,y):return tuple(x[j-2]*y[j-1]-x[j-1]*y[j-2] for j in range(3))
def bar(x):return tuple(u.conjugate() for u in x)
def coord(x,U):return tuple(dot(u,x) for u in U)
def lift(v,U):return tuple(sum(w*col[j] for w,col in zip(v,U)) for j in range(3))

def moments():
    # Integer curl stencil applied to a unit impulse. Store offsets from the source.
    columns=[]
    for j in range(6):
        b=basis[j%3]
        support={zero:zero}
        for u in basis:
            # C* = - adjoint-difference cross, C = forward-difference cross.
            d=1 if j<3 else -1
            x=scale(d,u)
            support[x]=scale(-d,cross(u,b))
            support[zero]=plus(support[zero],support[x],-1)
        assert all(sum(w[k] for w in support.values())==0 for k in range(3))
        col=[sum(x[i]*f[k] for x,f in support.items()) for i in range(3) for k in range(3)]
        columns.append(col+[0]*9 if j<3 else [0]*9+col)
    gram=[[dot(x,y) for y in columns] for x in columns]
    assert all(t==2*(i==j) for i,row in enumerate(gram) for j,t in enumerate(row))
    return dict(gram=gram,sharp_relative_residuals={
        str(n):[math.sqrt(sum(gram[j][j] for j in range(m,n))/(2*n)) for m in range(n+1)]
        for n in (3,6)})

def test(N,d):
    xi=tuple(cmath.exp(1j*math.tau*t/N)-1 for t in d)
    p=norm(xi)
    def C(x):return cross(xi,x)
    def Ct(x):return scale(-1,cross(bar(xi),x))
    pivot=min(range(3),key=lambda i:abs(xi[i]))
    f=unit(Ct(basis[pivot]))
    g=unit(Ct(bar(f)))
    U=(f,g)
    assert abs(dot(f,g))<1e-12 and max(abs(dot(xi,v)) for v in U)<1e-12
    def maxwell(E,B):
        B=plus(B,C(E),-a)
        return plus(E,Ct(B),a),B
    def scalar(q,w):
        q=plus(q,w,a)
        return q,plus(w,q,-a*p*p)
    def local(q,w):
        x,y=q[:3],q[3:]
        u,v=w[:3],w[3:]
        return plus(Ct(u),Ct(C(plus(y,v,a)))),plus(C(v),C(Ct(x)),-1)
    def nonlocal_read(q,w):
        return lift(w,U),scale(-1,C(lift(q,U)))
    def diff(X,Y):return max(norm(plus(x,y,-1)) for x,y in zip(X,Y))
    local_err=global_err=constraint=0.
    for j in range(6):
        E,B=(Ct(basis[j]),zero) if j<3 else (zero,C(basis[j-3]))
        w=tuple(int(i==j) for i in range(6))
        q=scale(-a if j>=3 else 0,w)
        r=scale(-1/(p*p),coord(Ct(B),U))
        v=coord(E,U)
        for _ in range(97):
            L=local(q,w)
            A=nonlocal_read(r,v)
            local_err=max(local_err,diff(L,(E,B)))
            global_err=max(global_err,diff(A,(E,B)))
            for e,b in (L,A):
                constraint=max(constraint,abs(dot(xi,e)),abs(dot(bar(xi),b)))
            E,B=maxwell(E,B)
            q,w=scalar(q,w)
            r,v=scalar(r,v)
    # Exact positive-frequency scalar preparations. w^0=1, q^- = a/(exp(-i theta)-1).
    phase=cmath.exp(-2j*math.asin(a*p/2))
    columns=[]
    plane_err=0.
    for j in (0,1):
        w=tuple(int(i==j) for i in range(6))
        q=scale(a/(phase-1),w)
        target=local(q,w)
        columns.append(coord(target[0],U))
        for t in range(97):
            plane_err=max(plane_err,diff(local(q,w),tuple(scale(phase**t,z) for z in target)))
            q,w=scalar(q,w)
    absdet=abs(columns[0][0]*columns[1][1]-columns[0][1]*columns[1][0])
    assert abs(absdet-p*abs(xi[2]))<1e-12
    assert max(local_err,global_err,constraint,plane_err)<1e-10
    return dict(N=N,d=d,local_two_abs_det=absdet,local_two_abs_det_over_p2=absdet/(p*p),
                local_six_max_error=local_err,nonlocal_two_max_error=global_err,
                max_constraint=constraint,local_two_plane_error=plane_err)

def leakage(n):
    # Along z, the first column of U has a single nonzero entry -conj(xi_z)/p.
    # A local 3D convolution would give a local 1D stencil on this restriction.
    sym=[0j]+[-(cmath.exp(-1j*math.tau*j/n)-1)/abs(cmath.exp(1j*math.tau*j/n)-1) for j in range(1,n)]
    coeff=[sum(z*cmath.exp(-1j*math.tau*j*r/n) for j,z in enumerate(sym))/n for r in range(n)]
    assert abs(sum(abs(z)**2 for z in coeff)-(n-1)/n)<1e-12
    return dict(n=n,energy_outside_radius_4=sum(abs(z)**2 for z in coeff[5:-4]))
if __name__=='__main__':
    runs=[test(n,d) for n in (16,32,64,128) for d in ((1,2,-1),(1,2,0),(0,0,1))]
    data=dict(a=a,steps=96,moments=moments(),runs=runs,nonlocal_slice=[leakage(n) for n in (32,64,128,256)])
    Path(__file__).with_name("results.json").write_text(json.dumps(data,indent=2)+"\n")
    print(data["moments"],data["nonlocal_slice"])
    print([r["local_two_abs_det_over_p2"] for r in runs])
    print({k:max(r[k] for r in runs) for k in list(runs[0])[4:]})
