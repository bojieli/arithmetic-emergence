"""Exact rational edge brackets plus independent finite-time and source tests."""
from fractions import Fraction as Q
from math import log,sqrt,exp,cos,pi,sin
from pathlib import Path
import json

def D(r):
    return -.2*log(r)/(2+r-1/r)

def bracket():
    l=Q(4152118408,10**10)
    u=Q(4152118409,10**10)
    def bound(x):
        # -log x = 2 atanh((1-x)/(1+x)).
        y=(1-x)/(1+x)
        M=23
        p=sum(2*y**(2*j+1)/(2*j+1) for j in range(M))
        e=2*y**(2*M+1)/((2*M+1)*(1-y*y))
        z=5*(2+x-1/x)
        assert 0<y<1 and z>0
        return p/z,(p+e)/z
    def det(x):
        a,b=bound(x)
        f=lambda q:(x*q+Q(76,5))*((1/x-2)*q+Q(76,5))
        return f(a)-b*b,f(b)-a*a
    assert det(l)[1]<0 and det(u)[0]>0
    a,b=bound(u)[0],bound(l)[1]
    assert Q(2584,100)<a<b<Q(2585,100)
    low=((2+l)*a+Q(1,5))*((1/u-2)*a+Q(1,5))-b*b
    assert low>5
    return dict(l=str(l),u=str(u),left_upper=float(det(l)[1]),right_lower=float(det(u)[0]),
                D_interval=[float(a),float(b)],odd_shifted_lower=float(low))

def find():
    a,b=.41521,.41522
    for _ in range(48):
        x=(a+b)/2
        v=D(x)
        f=(x*v+15.2)*((1/x-2)*v+15.2)-v*v
        if f>0:b=x
        else:a=x
    return (a+b)/2

def apply(l,initial,n,source):
    x,y=initial
    for i in range(n):
        x,y=(2-(.8-.2*log(abs(U[i%4]))+l)/d)*x-y+source/d,x
    return x,y

def scan(l):
    a,c=apply(l,(1,0),4,0)
    b,e=apply(l,(0,1),4,0)
    x,y=apply(l,(0,0),4,1)
    det=(1-a)*(1-e)-b*c
    if l>0:
        v=((1-e)*x+b*y)/det
        q=((1-a)*y+c*x)/det
        signal=[apply(l,(v,q),i,1)[0] for i in range(4)]
        pole=l*sum(signal)/4
    else:pole=None
    return dict(l=l,q=a+e,M=[a,b,c,e],det=det,pole=pole,energy=1/(.2+l),
        switched=[dict(m=m,forced=apply(l,(0.,0.),4*m,1)[0],homogeneous=apply(l,(1.,0.),4*m,0)[0]) for m in (1,4,16,64,256)])

def energy_response(l):
    # Even-about-peak, antiperiodic block. Decouple the carrier eigenvector
    # from its one-dimensional orthogonal complement.
    acc=[d*(U[1]-U[0]),d*(U[0]-3*U[1])]
    s=[2*x+l*y for x,y in zip(acc,U)]
    X=-l-r*d-.2
    Y=-l-d/r-.2
    z=X*Y-d*d
    a,b=s
    v=[(a*Y-b*d)/z,(b*X-a*d)/z]
    proj=sum(x*y for x,y in zip(v,U))/(U[0]**2+U[1]**2)
    K=-sum(x*y for x,y in zip(acc,U))/(U[0]**2+U[1]**2)
    assert abs(proj-(2*K-l)/(.2+l))<1e-9
    return dict(l=l,K=K,projection=proj)

def nonlinear(L,amp):
    # On x,y-staggered sector the other two axes contribute +10 to the Laplacian.
    N=5*L
    k=2*pi/N
    l=4*sin(5*k/2)**2+sin(k/2)**2
    P=[cos(k*i) for i in range(N)]
    Q=[(-1)**i for i in range(N)]
    def trajectory(sign):
        v=[s*A*(1+sign*amp*p/(.2+l)) for p,s in zip(P,Q)]
        prev=v.copy(); proj=[];t=0
        for i in range(16):
            a=U[i%4]*(-1)**(i//4)
            proj.append(2/N*sum(z*s*p for z,s,p in zip(v,Q,P))/a)
            t+=sum(v)/N
            old=v
            v=[2*z-prev[j]+(-10*z+.25*(old[j-1]+old[(j+1)%N]-2*z)+old[j-5]+old[(j+5)%N]-2*z+
                z*(.1*log(z*z)-1-sign*amp*P[j]))/d for j,z in enumerate(old)]
            prev=old
        return proj,t/16
    p,x=trajectory(1)
    q,y=trajectory(-1)
    estimates=[(i-j)/(2*amp) for i,j in zip(p,q)]
    return dict(L=L,amp=amp,l=l,target=1/(.2+l),worst=max(abs(z-1/(.2+l)) for z in estimates),static_mean=(x-y)/(2*amp))

if __name__=='__main__':
    cert=bracket()
    r=find();d=D(r);A=exp(5*(16-(1-r)*d))
    U=[A,r*A,-r*A,-A]
    X=(2+r)*d+15.2;Y=(1/r-2)*d+15.2
    anti=(X+Y-sqrt((X-Y)**2+4*d*d))/2
    eta=(r*d+15.2)/d
    data=dict(certificate=cert,r=r,D=d,dt=1/sqrt(d),peak=A,anti=anti,residue=(1+eta)**2/(2*(1+eta*eta)),
        probes=[scan(l) for l in [0,1e-8,1e-6,1e-4,.01]],
        controls=[nonlinear(L,e) for L in (20,80,320) for e in (1e-4,1e-5,1e-6)])
    data["energy_response"]=[energy_response(l) for l in (0,1e-6,.001,.1)]
    print(data["energy_response"])
    assert max(v['worst'] for v in data['controls'] if v['amp']==1e-6)<1e-6
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
