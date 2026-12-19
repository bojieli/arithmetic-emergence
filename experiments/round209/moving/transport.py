"""Independent continuum detector speeds from conserved positive charge weights."""
from settings import *
import json
from math import atanh
def continuum(v,n):
    q=leg(n,0.,cut);ang=leg(n,-1.,1.)
    den=total=second=other=0.
    eps=mean*v/c2
    for p,b in q:
        y=b*(p*profile(p))**2;omega=hypot(mass,speed*p)
        u=c2*p/omega
        den+=y*omega
        second+=y*omega*u*u/(3*c2)
        for x,d in ang:
            total+=.5*d*y*omega*(u*x+v)/(1+u*x*v/c2)
            other+=.5*d*y*sqrt(omega**2+c2*(eps*eps+2*eps*p*x))
    return dict(boost=total/den,shift=v*den/other,small_velocity_ratio=1-second/den)
def torus(c):
    L,M=c['period'],c['M'];alpha=tau/L
    y=table(L,M,c['velocity'],c['mode']);K=c['K'];H=c['H'];d=c['h']
    w=x=0.
    # The limiting positive scalar charge sums, excluding finite-d corrections.
    for i in range(-M,M+1):
        for j in range(-M,M+1):
            r=i*i+j*j
            if r>M*M:continue
            for a in range(-M,M+1):
                weight=y[(a+M)*(M*M+1)+r]**2
                w+=weight*hypot(mass,speed*alpha*sqrt(r+a*a))
                x+=weight*c2*alpha*a
    return x/w
if __name__=='__main__':
    out={}
    linear=json.loads(Path('linear.json').read_text())['pairs']
    for j in (0,1,2,3):
        for name,c in jobs(j).items():
            if c['gamma']or not c['velocity']:continue
            v=c['velocity']
            record=continuum(v,96)
            t=continuum(v,48)
            assert abs(record[c['mode']]-t[c['mode']])<1e-11
            observed=linear[name]['charge']['mean']
            finite=torus(c)
            out[name]=dict(**record,v=v,limit=record[c['mode']],torus=finite,observed=observed)
            print(name,record[c['mode']],finite,observed)
    Path('transport.json').write_text(json.dumps(out,indent=1)+'\n')
