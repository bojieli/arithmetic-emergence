"""Integer block refinement checks. Python 3.10+, standard library only."""
from pathlib import Path
from math import gcd,lcm
from itertools import product
import json,random

def step(state,g,p,flip=False,c=0):
    x,y,w,z=state;d=1 if g.isupper() else -1
    if g in 'Xx':
        x+=d
        if flip:z=-z
    if g in 'Yy':
        y+=d;z+=d*(-(x%2) if flip else x)
    if g in 'Ww':
        w+=d;z+=d*c*x
    return x,y,w,z%p

def walk(state,word,p,flip=False,c=0):
    for g in word:state=step(state,g,p,flip,c)
    return state

def choices(p,r,flip=False):
    a=r*(r%2) if flip else r*r
    if not a:return []
    return [p*g for g in range(1,a+1) if a%g==0 and gcd(p,a//g)==1]

def embeds(x,r,a,q):
    return (*[r*u for u in x[:3]],(a*x[3])%q)

def main():
    data={}
    counts=dict(order_checks=0,edge_checks=0,twist_checks=0)
    for flip in [False,True]:
        for p,r in product(range(2,15),range(2,10)):
            possible=choices(p,r,flip)
            a=r*(r%2) if flip else r*r
            good=[]
            square='X'*r+'Y'*r+'x'*r+'y'*r
            for q in range(1,p*r*r+1):
                z=walk((0,0,0,0),square,q,flip)[3]
                assert z==a%q
                y=0;seen=set()
                for _ in range(p):
                    seen.add(y);y=(y+z)%q
                counts['order_checks']+=1
                if y==0 and len(seen)==p:
                    good.append(q)
                    for state,g in product([(0,0,0,0),(1,-2,-1,p-1),(-3,1,0,1)],'XxYyWw'):
                        assert embeds(step(state,g,p,flip),r,a,q)==walk(embeds(state,r,a,q),g*r,q,flip)
                        counts['edge_checks']+=1
            assert good==possible
    for p,r in product(range(2,13),range(2,8)):
        for q in choices(p,r):
            for c,b in product(range(-4,5),range(-4,5)):
                state=(1,-3,1,1)
                match=embeds(step(state,'W',p,c=c),r,r*r,q)==walk(embeds(state,r,r*r,q),'W'*r,q,c=b)
                assert match==((b-c)%p==0)
                counts['twist_checks']+=1
    data['checks']=counts
    data['examples']={}
    for r in [2,3,4,5,6,7,10,11,13,25]:
        qs=choices(12,r)
        data['examples'][r]=dict(faithful=qs,first_harmonic=[q for q in qs if (12*r*r//q)%12==1],flip=choices(12,r,True))
    # Exhaustive squares of the divisibility diagram: 1 -> r, 1 -> M, both -> M*r.
    cases=0;excluded=0;witness={}
    for p in range(2,17):
        ell=next(j for j in range(2,p+1) if p%j==0)
        for r in range(2,51):
            M=1
            while p*M*M<=r*r:M*=ell
            for q in choices(p,r):
                t=p*r*r//q
                via_r=q*M*M
                via_M=p*M*M*r*r
                assert (via_r==via_M)==(t==1)
                assert (t%(p*M*M)==1)==(t==1)
                cases+=1
                if t!=1 and t%p==1:
                    excluded+=1
                    if p==12 and r==5:witness=dict(p=p,r=r,M=M,q=q,turns=t,via_r=via_r,via_M=via_M)
    data['global']=dict(cases=cases,local_aliases_ruled_out=excluded,witness=witness)
    # A coherent nonlinear tower that only records 2- and 3-primary refinements.
    def P(n):
        u=1
        for j in [2,3]:
            while n%j==0:u*=j;n//=j
        return 12*u*u
    for n,r in product(range(1,61),range(1,41)):
        assert P(n*r)//gcd(P(n*r),r*r)==P(n)
    data['counterfamily']={n:P(n) for n in range(1,31)}
    # Direct composition of words, no roots of unity rounded in comparisons.
    rng=random.Random(1612);tested=0
    for n,r,s in product(range(1,8),range(1,7),range(1,6)):
        word=''.join(rng.choice('XxYyWw') for _ in range(22))
        for periods in [P,lambda j:12*j*j]:
            a,b,c=periods(n),periods(n*r),periods(n*r*s)
            start=(3,-3,2,a-1)
            end=walk(start,word,a)
            via=embeds(embeds(end,r,r*r,b),s,s*s,c)
            fine=walk(embeds(start,r*s,(r*s)**2,c),''.join(g*(r*s) for g in word),c)
            assert via==fine;tested+=1
    data['paths']=tested
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(counts,data['global'],data['examples'])
if __name__=='__main__':main()
