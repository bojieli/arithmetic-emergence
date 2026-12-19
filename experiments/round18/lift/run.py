"""Reproduce with Python 3.10+ and its standard library."""
from itertools import product
from math import pi,sin
from pathlib import Path
import random,json

def step(s,g,p):
    x,y,a,b=s
    d=1 if g.isupper() else -1
    if g in 'Xx':x+=d
    else:
        y+=d
        a=(a+d*x)%p
        if g in 'Yy':b=(b+d*x)%p
    return x,y,a,b

def walk(s,w,p):
    for g in w:s=step(s,g,p)
    return s

def enumerate_loops():
    out=[]
    for R in range(2,11,2):
        count=0
        areas=set()
        for word in product('XxVv',repeat=R):
            x,y,z,_=walk((0,0,0,0),word,1001)
            if x or y:continue
            count+=1
            areas.add(z if z<=500 else z-1001)
            x,y,a,b=walk((3,2,17,4),''.join(word).replace('V','Y').replace('v','y'),1001)
            assert (a-b)%1001==13
        assert max(map(abs,areas))==R*R//16
        out.append(dict(length=R,count=count,max_area=max(areas)))
    return out

def operator_tests():
    # Periodic base length p makes the flux compatible with the wrap.
    # Values in Z suffice because the identity holds over any scalar field.
    rng=random.Random(3057)
    checks=0
    for p in [3,5,12]:
        vals={s:rng.randrange(-100,101) for s in product(range(p),repeat=4)}
        def at(s,w):
            return vals[tuple(u%p for u in walk(s,w,p))]
        q=0
        for s in vals:
            # C=XV−VX. Compute C* C without symbolic simplification.
            c=lambda w:at(s,w+'XV')-at(s,w+'VX')
            v=c('vx')-c('xv')
            x,y,a,b=s
            assert v==2*vals[s]-vals[x,y,(a+1)%p,b]-vals[x,y,(a-1)%p,b]
            q+=vals[s]*v-c('')**2
            checks+=1
        assert q==0
    return checks

def main():
    data=dict(loops=enumerate_loops(),operator_entries=operator_tests())
    B=2*pi/12
    rows=[]
    for m in [1,2,4,8,16,32,64]:
        n=m*m
        p=12*n*n
        def gap2(side,scale):
            x,y,a,b=walk((0,0,0,0),'X'*side+'V'*side+'x'*side+'v'*side,p)
            assert x==y==b==0 and a==side*side
            return scale*(2*sin(pi*a/p))**2
        normal=gap2(1,n**2)
        comm=gap2(1,n**4)
        longer=gap2(m,n**2)
        assert normal<=B**2/n**2*(1+1e-14)
        assert abs(comm-B**2)<=B**4/(12*n**4)+1e-15
        assert abs(longer-B**2)<=B**4/(12*n**2)+1e-15
        rows.append(dict(n=n,period=p,ordinary=normal,curvature=comm,longer=longer,
                         longer_word_length=4*m,neutral_speed_sq_two_open_paths=4*n*n))
    data.update(target_squared=B**2,frequencies_squared=rows)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data)
if __name__=='__main__':main()
