"""Radial SU(2) textures in a 3-ball, constant outside. Numerical pullback volume.
No quaternion sign identification: target is S^3, not SO(3).
"""
from math import sin,cos,pi,hypot,fsum
import json,random
from pathlib import Path
def measure(path,n):
    # Meridional quaternion (scalar, radial component). Dot with oriented tangent
    # determinant gives sin(delta) approximately delta. Converges for smooth lifts.
    x,y=path(0); total=[]
    for j in range(1,n+1):
        u,v=path(j/n)
        total.append((y*y+v*v)*(x*v-y*u))
        x,y=u,v
    return fsum(total)/pi
def field(k,d):
    def p(r):
        theta=k*pi*(r+d*sin(2*pi*r)/(2*pi))
        return cos(theta),sin(theta)
    return p
def prod(f,g):
    def p(r):
        x,y=f(r);u,v=g(r)
        return x*u-y*v,x*v+y*u
    return p
def power(f,b):
    def p(r):
        x,y=f(r)
        z=complex(x,y)**b
        return z.real,z.imag
    return p
def transition(t):
    # At r=1, texture always equals identity. At r=0 and t=.5 normalization fails.
    def p(r):
        x,y=field(1,.0)(r)
        a,b=1-t-t*x,-t*y
        return a/hypot(a,b),b/hypot(a,b)
    return p
def main():
    rng=random.Random(77)
    pairs=[(a,b,rng.uniform(-1.8,1.8),rng.uniform(-1.8,1.8))
           for a in range(-4,5) for b in range(-4,5)]
    out={}
    for n in [32,128,512,2048]:
        errors=[]
        for a,b,d,e in pairs:
            f=field(a,d);g=field(b,e)
            for h,target in [(prod(f,g),a+b),(power(f,b),a*b)]:
                errors.append(abs(measure(h,n)-target))
        out[n]=dict(cases=len(errors),max_error=max(errors),bad=sum(x>=.5 for x in errors))
    assert out[2048]['bad']==0
    jump=[(t,abs(1-2*t),measure(transition(t),8192) if t!=.5 else None)
        for t in [0,.25,.49,.499,.5,.501,.51,.75,1]]
    out['jump']=jump
    out['group']=dict(identity=measure(field(0,0),2048),negation=measure(lambda r:tuple(-v for v in field(1,0)(r)),2048))
    print(out)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
