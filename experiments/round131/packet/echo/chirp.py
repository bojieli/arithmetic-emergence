from cmath import exp
from math import tau,gcd,sqrt
from pathlib import Path
import json
def check():
    tests=errors=0;mx=0.;chirps=0
    for d in range(2,32):
        for a in range(1,d):
            if gcd(a,d)!=1:continue
            chirps+=1
            offset=.5*(a*d%2)
            g=[sum(exp(1j*tau*(-a*l*l/2+(j+offset)*l)/d) for l in range(d))/d for j in range(d)]
            mx=max(mx,max(abs(abs(v)-1/sqrt(d)) for v in g))
            for l in range(-d,2*d):
                z=sum(v*exp(-1j*tau*(j+offset)*l/d) for j,v in enumerate(g))
                mx=max(mx,abs(z-exp(-1j*tau*a*l*l/(2*d))))
        for a in range(d):
            for b in range(-(d//2),d-d//2):
                tests+=1
                vals={((a*(l-b)**2-a*l*l)-(-2*a*b*l+a*b*b))%(2*d) for l in range(-d,d)}
                errors+=vals!={0}
    assert errors==0 and mx<1e-11
    return dict(identities=tests,fails=errors,chirps=chirps,max_complex_error=mx)
if __name__=='__main__':
    out=check();print(out);Path('chirp.json').write_text(json.dumps(out,indent=1)+'\n')
