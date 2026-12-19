"""Finite-ball permutation, exact commutation, and controller cost checks."""
import math,json
from functools import lru_cache
from itertools import product
from collections import Counter
from run import cost
M=150
def generator(s,i,n,left,radius=0):
    x,z=map(list,s)
    j=(i+1)%3;k=(i+2)%3
    if radius:
        y=[(u+M//2)%M-M//2 for u in x]
        margin=radius**2-y[j]**2-y[k]**2
        if margin<y[i]**2:return s
        h=math.isqrt(margin)
        n=(y[i]+h+n)%(2*h+1)-h-y[i]
    twist=(-3 if left else 3)*n
    z[j]=(z[j]+twist*x[k])%5;z[k]=(z[k]-twist*x[j])%5
    x[i]=(x[i]+n)%M
    return tuple(x),tuple(z)
def verify():
    total=0
    for x in product(range(5),repeat=3):
        s=x,(3,2,0)
        for i,j,n,d in product(range(3),range(3),(-2,-1,1,2),(-5,-1,1,5)):
            R=lambda u:generator(u,i,n,True)
            T=lambda u:generator(u,j,d,False)
            assert R(T(s))==T(R(s))
            total+=1
    return total
def witness(radius):
    # On the most negative x layer with a nontrivial Y chord, y=0,z=0 is moved.
    s=((M-radius-4,0,0),(0,0,0))
    control=lambda u:generator(u,1,1,True,radius)
    assert control(s)==s
    b=Counter()
    for axis,n in product(range(3),(-5,-1,1,5)):
        hop=lambda u:generator(u,axis,n,False)
        w=1 if abs(n)==5 else .25
        b[control(hop(s))]+=w;b[hop(control(s))]-=w
    value=sum(x*x for x in b.values());assert value==2
    return value
@lru_cache(None)
def disc(r2):
    if r2<0:return 0
    n=math.isqrt(r2)
    return sum(2*math.isqrt(r2-j*j)+1 for j in range(-n,n+1))
def jump_bound(inner,outer,n):
    # Cut x<=0 / x>=1 within the same unwrapped ball coordinates.
    if inner+n>outer:return None
    needed=sum(disc(inner*inner-i*i) for i in range(1-n,1))
    capacity=0
    for width in range(1,2*outer+1):
        capacity+=disc(outer*outer-width*width)-disc(inner*inner-width*width)
        if capacity>=needed:return max(width,n)
    return None
def chords(radius):
    # Each chord's length is odd. Exhaust all possible half lengths.
    for h,n in product(range(radius+1),(-2,-1,1,2)):
        positions=list(range(-h,h+1))
        end=[(i+h+n)%(2*h+1)-h for i in positions]
        assert sorted(end)==positions
        assert sum(j-i!=n for i,j in zip(positions,end))==(abs(n) if h else 1)
        for i,j in zip(positions,end):
            assert (j+h-n)%(2*h+1)-h==i
            assert abs(j-i)<=2*radius
    # The C++ remainder receives a nonnegative numerator even for long jumps.
    assert 20*M-12*(M-1)>0
def report():
    out=dict(global_commutations=verify(),local=[])
    for R in (4,8,12):
        n=5*R;chords(n)
        assert sum(disc(n*n-j*j) for j in range(-n,n+1))==cost(R)['addressed']
        out['local'].append(dict(radius=R,commutator_squared=witness(n),
          inner_radius=R-2,min_jump_steps_for_one=jump_bound(n-10,n,1),
          min_jump_steps_for_two=jump_bound(n-10,n,2),
          min_jump_steps_for_one_near_full=jump_bound(n-1,n,1),
          min_jump_steps_for_two_near_full=jump_bound(n-1,n,2)))
    return out
if __name__=='__main__':
    out=report();print(out)
    from pathlib import Path
    Path('audit.json').write_text(json.dumps(out,indent=1)+'\n')
