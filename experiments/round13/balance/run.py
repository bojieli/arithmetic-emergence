from pathlib import Path
import math as m,json
# exterior q = gravitational length / isotropic radius
def orbit(q,a,b):
    # g=-2 log(1-aq/2)/a, A=exp(b*g), N=exp(-g)
    g=-2*m.log1p(-a*q/2)/a if a else q
    z=q/(1-a*q/2)
    # specific angular momentum squared = A² r² z/(1-(1+b)z)
    # derivative with respect to ln r at fixed conserved quantities
    slope=2-2*b*z-1/(1-a*q/2)-(1+b)*z/(1-(1+b)*z)/(1-a*q/2)
    ratio=(1-(1+b)*z)*slope
    # independent check by radial effective potential curvature w.r.t. ln r
    def logN(x):return 2*m.log1p(-a*x/2)/a if a else -x
    J=z/(1-(1+b)*z)
    def second(step):
        def R(t):
            h=logN(q*m.exp(-t))+g
            return (1+J)*m.expm1(-2*h)-J*m.expm1(2*b*h-2*t)
        return -(R(step)+R(-step)-2*R(0))/(2*J*step**2)
    alt=(4*second(.001)-second(.002))/3
    assert abs(ratio-alt)<5e-8,(ratio,alt)
    return 2*m.pi*(1/m.sqrt(ratio)-1)
out=[]
for a in (0,.5,1,1.5,2):
    for b in (1,1-a/8):
        for q in (.001,.0001,.00001):
            val=orbit(q,a,b)/(6*m.pi*q)
            pred=(1+2*b+a/4)/3
            assert abs(val-pred)<8*q
            out.append(dict(a=a,b=b,q=q,precession_fraction=val,limit=pred,bend_fraction=(1+b)/2,weight=a))
            if q==.00001:print(out[-1])
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
