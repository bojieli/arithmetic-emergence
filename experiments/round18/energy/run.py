"""Constrained energy probes for the logarithmic wave on R^3 x S^1_12."""
from math import pi,log,sqrt,exp,cos,sin,fsum
from pathlib import Path
import json
if not __debug__:raise ValueError("Enable assertions")
a=.1; L=12.; q=2*pi/L; C=1+3*a; M0=L*(pi/a)**1.5
def reduced(m):
    # 2E/M0 minus the constant 2vP/M0.
    return C/m+m*(C+a-a*log(m))
def barrier():
    lo=2.;hi=exp(C/a)
    for _ in range(70):
        m=(lo+hi)/2
        if C*(1-m**-2)-a*log(m)>0:lo=m
        else:hi=m
    return dict(ratio=m,excess_E_per_M0=(reduced(m)-reduced(1))/2,
                half=(reduced(.5)-reduced(1))/2,double=(reduced(2)-reduced(1))/2)
def probe(k,w,y,e,n):
    # Gaussian integrated analytically. Quadrature over the relative circle.
    D=sqrt(1+e*e/2)
    def values(t):
        f=(1+e*cos(t))/D
        fp=-e*q*sin(t)/D
        ds=k+y*e*cos(t)
        return f,fp,ds
    grid=[values(2*pi*(j+.5)/n) for j in range(n)]
    j=y*e*e/(D*D)
    # Variance in the orthogonal complement of the charge direction.
    var=e*e/(D*D)*(q*q/2+y*y*(.5+3*e*e/8))-j*j
    lam=-w*j/var
    # psi_t = i*w*psi + lam*(psi_s - i*(k+j)*psi)
    def v(f,fp,ds):return complex(lam*fp,(w+lam*(ds-k-j))*f)
    charge=fsum(v(f,fp,ds).imag*f for f,fp,ds in grid)/n
    momentum=fsum((v(f,fp,ds).conjugate()*complex(fp,ds*f)).real for f,fp,ds in grid)/n
    mass=fsum(f*f for f,fp,ds in grid)/n
    entropy=fsum(f*f*log(f*f) for f,fp,ds in grid)/n
    energy=fsum((abs(v(f,fp,ds))**2+fp*fp+ds**2*f*f+(C+a)*f*f) for f,fp,ds in grid)/n-a*entropy
    excess=.5*(energy-(2*w*w+a))
    err=max(abs(mass-1),abs(charge-w),abs(momentum-k*w))
    assert err<1e-12
    assert abs(2*excess-(var+j*j+2*k*j+w*w*j*j/var-a*entropy))<1e-12
    return dict(epsilon=e,error=err,excess_E_per_M0=excess,scaled=4*excess/e**2,
                entropy=entropy,max_min_density=((1+e)/(1-e))**2)
def main():
    out=dict(M0=M0,barrier=barrier(),cases=[])
    print(out)
    for r in [0,1,2,3,6]:
        k=q*r;w=sqrt(C+k*k);beta=C/(w*w);y=-k*q*q/(2*w*w)
        margin=beta*q*q-2*a
        coeff=q*q+y*y+4*k*y+4*w*w*y*y/(q*q+y*y)-2*a
        rows=[probe(k,w,y,e,1024) for e in [.001,.01,.1,.3,.6,.9]]
        mesh=max(abs(row['excess_E_per_M0']-probe(k,w,y,row['epsilon'],256)['excess_E_per_M0']) for row in rows)
        assert abs(rows[0]['scaled']-coeff)<2e-6 and mesh<1e-11
        assert (rows[0]['scaled']<0)==(r>=2)
        out['cases'].append(dict(r=r,k=k,omega=w,beta=beta,margin=margin,y=y,
            coeff=coeff,rows=rows,mesh=mesh,runaway_E_per_M0=.5*(w*w/exp(200)+exp(200)*(w*w+a-200*a))))
        print(r,margin,coeff,[(row['epsilon'],round(row['excess_E_per_M0'],9)) for row in rows])
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
