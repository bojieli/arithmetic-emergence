from design import *
from design import sequence as standard
from trial import leg
from functools import lru_cache
from math import ceil
cut=tau/5;focus=34.35
def map_profile():
    result=json.loads(Path('recipe.json').read_text());eig=result['roots'][-1]
    wz=[(x,hypot(mass,speed*x),sqrt(b)*a)for (x,b),a in zip(leg(72,0.,cut),result['weights'])]
    ts=(4.95,4.05);data=[]
    for r,d in leg(32,0.,4.):
        data.append((r,[d/(pi*eig)*fsum(a*sin(x*r)*f(t*w)for x,w,a in wz)for t in ts for f in (cos,sin)]))
    def value(p):
        omega=hypot(mass,speed*p)
        a,b,c,d=[f(t*omega)for t in ts for f in (cos,sin)]
        return fsum((sin(p*r)/p if p else r)*(a*z[0]+b*z[1]+c*z[2]+d*z[3])for r,z in data)
    return value
profile=map_profile()
points=leg(128,0.,cut)
mean=fsum(w*(x*profile(x))**2*hypot(mass,speed*x)for x,w in points)/fsum(w*(x*profile(x))**2 for x,w in points)
def setup(d,L,mode,v,g):
    limit=cut+abs(v)*mean/c2 if mode=='shift' else (cut+abs(v)*hypot(mass,speed*cut)/c2)/sqrt(1-v*v/c2)
    M=ceil(limit*L/tau-1.e-10)
    c=config(d,L,0.,g,M,45,True,.1)
    c.update(velocity=v,mode=mode,origin=0.,drift=0.,nominal=v,mean=mean)
    return c
@lru_cache(maxsize=64)
def table(L,M,v,mode):
    h=tau/L;scale=1/sqrt(1-v*v/c2)
    data=[]
    for j in range(-M,M+1):
        z=j*h
        for a in range(M*M+1):
            w=hypot(mass,speed*h*sqrt(j*j+a))
            y=scale*(z-v*w/c2) if mode=='boost' else z-mean*v/c2
            f=scale*(w-v*z)/w if mode=='boost' else 1.
            q=hypot(sqrt(a)*h,y)
            data.append(f*profile(q) if q<=cut+1.e-13 else 0.)
    norm=fsum(abs(data[z*(M*M+1)+x*x+y*y])for z in range(2*M+1)for x in range(-M,M+1)for y in range(-M,M+1)if x*x+y*y<=M*M)
    return [.4*w/norm for w in data]
def sequence(c):return standard(c)+table(c['period'],c['M'],c['velocity'],c['mode'])
def jobs(j):
    d,L=(2,90) if j in (0,2) else (2,120) if j in (1,3) else (8,120)
    G=(0.,)if d==8 else (0.,.032)
    V=(.275,-.20) if j in (2,3) else (.20,.35) if d==2 else (.20,.35,.275,-.20)
    items=([('rest',0.)] if j not in (2,3) else [])+[(mode,v)for v in V for mode in ('boost','shift')]
    return {f'd{d}L{L}{mode}{"n" if v<0 else "p"}{round(abs(v)*1000)}g{round(g*1000)}':setup(d,L,mode,v,g)for g in G for mode,v in items}
