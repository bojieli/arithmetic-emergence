"""Python 3 standard library only. All tests use dimensionless units."""
import math,json
from pathlib import Path
from math import pi,sin,cos,sqrt

def dispersion(n,r,k,rho=0.,b=0.,a=0.,two=0.):
    t=2*pi*r/(12*n*n)
    q=k/n
    C=(2*n*n*sin(t/2))**2
    K=(2*n*sin(q/2))**2
    J=n*n*sin(t)
    C1=(2*n*n*sin(pi/(12*n*n)))**2
    M=1+a*C
    value=1+(1-two)*C+two*J**2+b*C*(C-C1)**2+K/M+2*rho*J*n*sin(q)
    speed=(n*sin(q)/M+rho*J*cos(q))/sqrt(value)
    return value,speed

def main():
    rows=[]
    for n in (1,2,4,8,16,32,64):
        def gap(r,**kw):return dispersion(n,r,0,**kw)[0]-1
        def skew(r):return (dispersion(n,r,1,rho=.5)[0]-dispersion(n,r,-1,rho=.5)[0])/4
        def inv(r):return (dispersion(n,r,1,a=1)[0]-1-gap(r))/(dispersion(n,0,1)[0]-1)
        assert abs(skew(1)+skew(-1))<1e-14
        assert gap(1,b=1)==gap(1)
        rows.append(dict(n=n,base_ratio=gap(2)/gap(1),two_ratio=gap(2,two=.5)/gap(1,two=.5),
                         higher_ratio=gap(2,b=1)/gap(1,b=1),skew=skew(1),kinetic_ratio=inv(1)))
    B=pi/6
    continuum=dict(base_ratio=4,two_ratio=4,higher_ratio=4*(1+9*B**4),skew=B/2,kinetic_ratio=1/(1+B**2))
    for key,v in continuum.items():assert abs(rows[-1][key]-v)<.0001
    data={'rows':rows,'continuum':continuum,'scan':{}}
    for name,kw in [('standard',{}),('two',dict(two=.5)),('higher',dict(b=1)),('kinetic',dict(a=1)),('skew',dict(rho=.5))]:
        vmax=0.;amin=1e10;count=0
        for n in (1,2,4,8):
            for r in range(12*n*n):
                for j in range(-32,33):
                    s,v=dispersion(n,r,j*pi*n/32,**kw)
                    assert s>=1-1e-12 and abs(v)<=1+1e-12
                    vmax=max(vmax,abs(v));amin=min(s,amin);count+=1
        data['scan'][name]=dict(samples=count,minimum=amin,max_abs_speed=vmax)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(rows[0],rows[-1],continuum,data['scan'])
if __name__=='__main__':main()
