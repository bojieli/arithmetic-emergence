"""Independent four-dimensional pole audit. Metric signature +---."""
from pathlib import Path
import math as m, json, random
R=random.Random(243911)
D=range(4)
g=(1,-1,-1,-1)
def dot(x,y):return m.fsum(a*b*s for a,b,s in zip(x,y,g))
def scale(x,b):return [b*a for a in x]
def add(x,y):return [a+b for a,b in zip(x,y)]
def mult(M,v):return [m.fsum(a*b for a,b in zip(row,v)) for row in M]
def project(A,x,y):return m.fsum(x[i]*g[i]*A[i][j]*g[j]*y[j] for i in D for j in D)
def tr(A):return m.fsum(A[i][i]*g[i] for i in D)
def dd(A,B):return m.fsum(A[i][j]*B[i][j]*g[i]*g[j] for i in D for j in D)
def transform(A,L):return [[m.fsum(L[i][a]*L[j][b]*A[a][b] for a in D for b in D) for j in D] for i in D]
def synth(frame,t):
    # T = coefficient matrix in (k,ex,ey). 
    q,r,s,a,b,c=t
    M=[[q,r,s],[r,a,b],[s,b,c]]
    return [[m.fsum(U[i]*V[j]*M[p][u] for p,U in enumerate(frame) for u,V in enumerate(frame)) for j in D] for i in D]
def rotate(e,f,t):
    return add(scale(e,m.cos(t)),scale(f,m.sin(t))),add(scale(e,-m.sin(t)),scale(f,m.cos(t)))
def observer(frame,u,t):
    k,x,y=frame
    e,f=rotate(*(add(z,scale(k,-dot(z,u)/dot(k,u))) for z in (x,y)),t)
    assert max(abs(dot(e,e)+1),abs(dot(f,f)+1),abs(dot(e,f)),abs(dot(e,u)),abs(dot(f,u)))<1e-11
    return e,f
def pol(A,p):
    e,f=p
    return (project(A,e,e)-project(A,f,f))/m.sqrt(2),m.sqrt(2)*project(A,e,f)
def pair(A,B,p):return sum(x*y for x,y in zip(pol(A,p),pol(B,p)))
def boost():
    d=[R.gauss(0,1) for i in range(3)]
    n=[0]+scale(d,1/m.hypot(*d))
    v=R.uniform(0,.85);t=1/m.sqrt(1-v*v)
    return [[t if i==j==0 else t*v*n[i+j] if i*j==0 else (i==j)+(t-1)*n[i]*n[j] for j in D] for i in D]
def random_coeff():return [R.uniform(-1,1) for _ in range(6)]
basis=[[1,0,0,1],[0,1,0,0],[0,0,1,0]]
ob0=[1,0,0,0]
def sample(traceless=False):
    t=random_coeff()
    if traceless:t[5]=-t[3]
    return synth(basis,t)
def audit():
    a1=a2=0.;maxcons=maxerror=maxobs=maxscalar=maxboost=maxrotation=0.
    negatives=[];traceless_error=0.;posmin=0
    for _ in range(1000):
        A=sample();B=sample()
        L=boost()
        F=[mult(L,y) for y in basis]
        AA=transform(A,L);BB=transform(B,L)
        q=F[0]
        for v in D:
            maxcons=max(maxcons,abs(dot(q,AA[v])),abs(dot(q,BB[v])))
        x=tr(AA)*tr(BB);y=dd(AA,BB)
        maxboost=max(maxboost,abs(x-tr(A)*tr(B)),abs(y-dd(A,B)))
        po=observer(F,ob0,0)
        tgt=pair(AA,BB,po)
        a1+=x*(y-tgt);a2+=x*x
        C=[row[:] for row in AA];C[0][0]+=.1
        diffs=[]
        for i in range(4):
            u=mult(boost(),ob0)
            theta=R.uniform(-m.pi,m.pi)
            p=observer(F,u,theta)
            z=pair(AA,BB,p)
            maxerror=max(maxerror,abs(z-(y-.5*x)))
            maxobs=max(maxobs,abs(z-tgt))
            # plus and cross rotate through twice the screen angle
            e,f=pol(AA,po)
            actual=pol(AA,p)
            co=m.cos(2*theta);si=m.sin(2*theta)
            maxrotation=max(maxrotation,abs(actual[0]-co*e-si*f),abs(actual[1]+si*e-co*f))
            # Polarization sum with an independent positive scalar residue
            for a in (0.,1/6,.5,1.):
                maxscalar=max(maxscalar,abs(z+a*x-(y-(.5-a)*x)))
                posmin=min(posmin,pair(AA,AA,p)+a*tr(AA)**2)
            diffs.append(abs(pair(C,BB,p)-pair(C,BB,po)))
        negatives.append(max(diffs))
        Z=sample(True)
        traceless_error=max(traceless_error,abs(tr(Z)*tr(A)))
    assert max(maxcons,maxerror,maxobs,maxscalar,maxboost,maxrotation)<1e-9
    assert abs(a1/a2-.5)<1e-11
    assert traceless_error==0 and posmin==0
    return dict(independent_pairs=1000,observers_per_pair=4,fitted_c=a1/a2,trace_regressor_norm2=a2,
      max_conservation_error=maxcons,max_tensor_error=maxerror,max_observer_change=maxobs,
      max_boost_error=maxboost,max_spin2_rotation_error=maxrotation,max_scalar_completion_error=maxscalar,
      nonconserved_median_max_observer_change=sum(sorted(negatives)[499:501])/2,
      nonconserved_detected=sum(x>1e-7 for x in negatives),traceless_sensitivity=traceless_error)
def pure():
    rows=[]
    A=synth(basis,[0,0,0,1,0,1])
    for c in (-.5,0,1/3,.5,.6,.75):
        rows.append(dict(c=c,residue=dd(A,A)-c*tr(A)**2,scalar=.5-c))
    return rows
def spacelike():
    # transverse momentum transfer, conserved static density and null probes
    source=[[float(i==j==0) for j in D] for i in D]
    q=[0,1,0,0];ray=synth(basis,[1,0,0,0,0,0])
    rows=[]
    for c in (-.5,0.,1/3,.5,.6):
        err=0
        for _ in range(200):
            L=boost();k=mult(L,q);A=transform(source,L);B=transform(ray,L)
            assert all(abs(dot(k,t))<1e-11 for t in A+B)
            slow=dd(A,A)-c*tr(A)**2
            light=dd(A,B)-c*tr(A)*tr(B)
            err=max(err,abs(light/(2*slow)-1/(2*(1-c))))
        assert err<1e-10
        rows.append(dict(c=c,bend_fraction=1/(2*(1-c)),gamma=c/(1-c),max_boost_error=err))
    return rows
def finite_range():
    # Additional massive scalar changes orbit calibration but not null contraction
    a=1/6;M=1
    rows=[]
    for R in (.01,.1,1.,5.,20.):
        force=1+2*a*(1+M*R)*m.exp(-M*R)
        def potential(x):return (1+2*a*m.exp(-M*x))/x
        h=R*.00001
        fd=R*R*(potential(R-h)-potential(R+h))/(2*h)
        assert abs(fd-force)<1e-8
        rows.append(dict(muR=M*R,newton_ratio=force,bend_fraction=1/force,finite_difference=fd))
    return rows
res=dict(audit=audit(),pure_trace=pure(),static=spacelike(),massive_scalar=finite_range())
print(json.dumps(res,indent=1))
Path(__file__).with_name('results.json').write_text(json.dumps(res,indent=2)+'\n')
