"""Reproducible one-detector experiment. Standard Python 3.10+, no external files."""
from pathlib import Path
from random import Random
import math, json, statistics
from itertools import product
BASE=Path(__file__).resolve().parent
if not __debug__: raise RuntimeError('enable assertions')

def cycle(n,rng):
    names=rng.sample(range(1<<30),n)
    return dict(zip(names,names[1:]+names[:1])),names[0]

def detector(succ,mark,random=None,repeats=1,blind=False):
    # The controller may reset and run a unary pulse word. Within a stride
    # trial, delivery does not depend on the bit returned by the sensor.
    tally=dict(pulses=0,observations=0,shots=0)
    def first(word,cap):
        x=mark
        for j in range(1,cap+1):
            for _ in word:x=succ[x]
            tally['pulses']+=len(word);tally['observations']+=1;tally['shots']+=repeats
            bit=(x==mark)
            if blind:bit=False
            if random is not None:
                prob=.90 if bit else .02
                bit=sum(random.random()<prob for _ in range(repeats))>repeats//2
            if bit:return j
        return None
    return first,tally

def discover(probe,limit):
    # No label, size, modulus, divisibility predicate or primes as input.
    clock='Z';n=probe(clock,limit);out=[];trace=[]
    if n is None:return None,trace
    while n>1:
        candidate=clock
        for k in range(2,n+1):
            candidate+=clock
            value=probe(candidate,n)
            if value is None:return None,trace
            if value<n:
                out.append(k);trace.append([n,k,value])
                # reject inconsistency, using only repeated addition
                if sum(value for _ in range(k))!=n:return None,trace
                clock=candidate;n=value;break
        else:return None,trace
    return out,trace

def oracle(n):
    ans=[]
    for k in range(2,n+1):
        while n%k==0:ans.append(k);n//=k
    return ans

def independent_control(n):
    # Explicit noncommuting square operators and addition by concatenation.
    def move(s,word):
        x,y,z=s
        for w in word:
            if w=='X':x=(x+1)%n
            if w=='x':x=(x-1)%n
            if w=='Y':y=(y+1)%n;z=(z+x)%n
            if w=='y':y=(y-1)%n;z=(z-x)%n
        return x,y,z
    tests=0
    for k,b in product(range(1,n+1),repeat=2):
        start=(2%n,3%n,1%n)
        w='X'*k+'Y'*b+'x'*k+'y'*b
        z='XYxy'
        assert move(start,w)==move(start,(z*k)*b)
        assert move(start,z*k+z*b)==move(start,z*(k+b))
        tests+=1
    return tests

def main():
    rng=Random(40217);rows=[]
    for n in range(1,129):
        succ,x=cycle(n,rng)
        probe,cost=detector(succ,x)
        ans,trace=discover(probe,128)
        assert ans==oracle(n)
        expected=n+sum(n*(k*(k-1)//2) for k in ans)
        assert cost['pulses']==expected
        rows.append(dict(n=n,factors=ans,trace=trace,**cost))
    trials=[]
    for r in [1,3,5,9,15]:
        for n in [36,37]:
            succ,x=cycle(n,rng)
            correct=wrong=reject=0
            for _ in range(200):
                probe,_=detector(succ,x,rng,r)
                ans,_=discover(probe,128)
                if ans is None:reject+=1
                elif ans==oracle(n):correct+=1
                else:wrong+=1
            def error(e):
                return sum(math.comb(r,j)*e**j*(1-e)**(r-j) for j in range(r//2+1,r+1))
            d=rows[n-1]
            positive=1+sum(p-1 for p in d['factors'])
            negative=d['observations']-positive
            bound=min(1.,positive*error(.10)+negative*error(.02))
            trials.append(dict(n=n,repeats=r,correct=correct,wrong=wrong,rejected=reject,
                               failure_bound=bound,ideal_shots=r*d['observations']))
    # Exact equivalence of the bounded pulse experiment on two periods.
    tables={}
    for n in [35,37]:
        succ,x=cycle(n,rng)
        tables[n]=[detector(succ,x)[0]('Z'*k,6) for k in range(1,7)]
        assert all(t is None for t in tables[n])
        assert detector(succ,x)[0]('Z'*5,7)==(7 if n==35 else None)
        assert discover(detector(succ,x,blind=True)[0],128)[0] is None
    # Unreachable components and nonfaithful generator.
    succ,x=cycle(36,rng)
    doubled={v:succ[w] for v,w in succ.items()}
    assert discover(detector(doubled,x)[0],128)[0]==[2,3,3]
    assert discover(detector({x:x},x)[0],128)[0]==[]
    result=dict(clean=rows,noisy=trials,bounded=tables,rectangle_checks=sum(independent_control(n) for n in range(2,16)))
    (BASE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print('rectangle checks',result['rectangle_checks'])
    for n in [36,37,72,127,128]:print(rows[n-1])
    for r in trials:print(r)
if __name__=='__main__':main()
