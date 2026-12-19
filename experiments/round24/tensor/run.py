"""Conserved-source tensor exchange. Python standard library only."""
import math, json
from pathlib import Path
from math import pi, sqrt, exp, fsum
a=.1
def grid(lo,hi,n):
    assert n%2==0
    h=(hi-lo)/n
    return [(lo+i*h,(1 if i in (0,n) else 4 if i%2 else 2)*h/3) for i in range(n+1)]

def evaluate(A,c,v,n):
    # Rest p polar axis along x. Both +/- directions give the same integrand.
    gm=1/sqrt(1-v*v);angles=grid(0,1,n//2)
    rows=[];ward=0
    for u,weight in grid(0,10,n):
        p=u*sqrt(a)
        j=p*p/4
        E=A-j
        full=[];drop=[]
        for z,w in angles:
            y=sqrt(1-z*z)
            X=j*y*y;Y=j*z*z;Z=j;XY=-j*z*y
            # Use lab-frame boost of rest stress. Wavevector (Gamma v p_x, Gamma p_x, p_y,0)
            tt=gm*gm*(E+v*v*X)
            tx=gm*gm*v*(E+X);ty=gm*v*XY
            xx=gm*gm*(X+v*v*E);yy=Y;zz=Z;xy=gm*XY
            k=gm*z
            ward=max(ward,p*max(abs(-v*k*tt+k*tx+y*ty),
                                abs(-v*k*tx+k*xx+y*xy),
                                abs(-v*k*ty+k*xy+y*yy)))
            # Use p^2 / |lab propagator denominator| with volume factor.
            jac=1/(gm*(k*k+y*y-(v*k)**2))
            spatial=xx**2+yy**2+zz**2+2*xy**2
            rest=tt**2+spatial-c*(-tt+xx+yy+zz)**2
            current=2*(tx**2+ty**2)
            full.append(w*jac*(rest-current)/(1-c))
            drop.append(w*jac*rest/(1-c))
        rows.append((weight*exp(-u*u/2)*sqrt(2/pi),fsum(full),fsum(drop)))
    return [fsum(x[0]*x[i] for x in rows) for i in (1,2)]+[ward]

def experiment(A,c,n):
    K=evaluate(A,c,0,n)[0]
    J=A*A+(6*c-2)/(1-c)*A*a/4+(3-9*c)/(1-c)*3*a*a/16
    assert abs(K-J)<1e-11
    check=[]
    for v in [.002,.004,.2,.6,.9]:
        full,drop,err=evaluate(A,c,v,n)
        assert err<1e-10 and abs(full/K-sqrt(1-v*v))<1e-11
        check.append(dict(v=v,ward=err,covariance=full/K-sqrt(1-v*v),
                          full_ratio=full/K,drop_ratio=drop/K))
    def estimate(key):
        def d(i):return 1+2*(check[i][key]-1)/check[i]['v']**2
        return (4*d(0)-d(1))/3
    assert abs(estimate('full_ratio'))<1e-7
    return dict(c=c,binding_per_kappa=K*(pi/a)**3*sqrt(pi*a/2)/(4*pi*pi),weighted=K,
                excess_over_binding=estimate('full_ratio'),drop_flux_excess=estimate('drop_ratio'),
                velocities=check)

def lens(A,b,n):
    # Integrate T00+Tzz in a straight cylinder in position space.
    cyl=grid(0,b,n);axis=grid(-9/sqrt(a),9/sqrt(a),n)
    projected=0.
    w2=A-a/2
    projected=fsum(2*pi*r*dr*fsum(dz*exp(-a*(r*r+z*z))*(w2+a*a*z*z) for z,dz in axis) for r,dr in cyl)
    P=projected/(A*(pi/a)**1.5)
    return dict(b=b,projected_ratio=P,expected=1-exp(-a*b*b),deflection_per_GM=4*P/b,
                alt_deflection_per_GM=3*P/b)

def main():
    cases=[]
    for j in [0,3]:
        A=1+(.5*pi*j/3)**2+3.5*a
        tests=[experiment(A,c,64) for c in (.5,1/3)]
        for t in tests:
            coarse=experiment(A,t['c'],32)
            t['mesh']=abs(t['weighted']-coarse['weighted'])
        rays=[lens(A,b,256) for b in [.5,2,5,10,20]]
        for r in rays:
            r['mesh']=abs(r['projected_ratio']-lens(A,r['b'],128)['projected_ratio'])
            assert abs(r['expected']-r['projected_ratio'])<1e-6
        cases.append(dict(mode=j,flat_mass=A*(pi/a)**1.5,tests=tests,rays=rays))
        print(j,[(t['binding_per_kappa'],t['excess_over_binding'],t['drop_flux_excess'],t['mesh']) for t in tests],rays)
    Path('results.json').write_text(json.dumps(cases,indent=2)+'\n')
if __name__=='__main__':main()
