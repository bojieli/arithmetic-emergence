"""Primitive walks and checks, Python 3.10+."""
from collections import Counter
import math,itertools,json
from pathlib import Path
O=(0,0,0,0)
def shift(s,g,p):
    x,y,w,z=s
    d=1 if g.isupper() else -1
    if g.upper()=='X':x+=d
    elif g.upper()=='Y':y+=d;z+=d*x
    else:assert g.upper()=='W';w+=d
    return (x,y,w,z%p if p else z)
def route(s,u,p):
    for g in u:s=shift(s,g,p)
    return s
def inv(u):return ''.join(reversed(u)).swapcase()
def prog(g,n):return (g if n>=0 else inv(g))*abs(n)
def comm(a,b):return a+b+inv(a)+inv(b)
def neighbors(s,p):
    return {shift(s,g,p) for g in 'XxYyWw'}
def sq(s,p):
    return sorted(sum(len(neighbors(t,p)&neighbors(u,p))-1 for u in neighbors(s,p)-{t}) for t in neighbors(s,p))
def reframe(s,a,b,k,p):
    x,y,w,z=s
    return (a*x+p*w,y,k*x+b*w,a*z%p)
def main():
    data={}
    for p in [0,2,3,4,5,6,8,9,10,12,15,16,25,30]:
        def mod(x):return x%p if p else x
        Z=comm('X','Y')
        n=0
        for a,b in itertools.product(range(-12,13),repeat=2):
            A=prog('X',a);B=prog('Y',b);C=prog(Z,a);D=prog(Z,b)
            for s in [O,(1,-2,-1,mod(1))]:
                def test(word,v):
                    assert route(s,word,p)==(*s[:3],mod(s[3]+v))
                test(C+D,a+b);test(comm(A,B),a*b);test(comm(B,A),-a*b)
                test(comm(C,D),0);test('X'+C+'x',a)
                test(prog(C,b),a*b)
                n+=1
        signatures=sq(O,p)
        assert signatures==[2]*4+[4]*2
        # Assignment expressed using images of the generators; probe shuffled direction choices.
        signs=Counter()
        for a,b in itertools.permutations('XxYy',2):
            if a.lower()==b.lower():continue
            signs[route(O,comm(a,b),p)[3]]+=1
        assert signs==(Counter({1:4,mod(-1):4}) if p!=2 else Counter({1:8}))
        entry=dict(operand_start_combinations=n,squares=signatures,frame_counts=dict(signs))
        if not p:data['infinite']=entry;continue
        cases=0
        for a in range(1,p):
            if math.gcd(a,p)!=1:continue
            b=pow(a,-1,p);k=(a*b-1)//p
            assert a*b-p*k==1
            for s in [O,(1,-2,-1,1),(4,2,3,0)]:
                for g in 'XYW':
                    image={'X':prog('X',a)+prog('W',k),'Y':'Y','W':prog('X',p)+prog('W',b)}[g]
                    assert reframe(shift(s,g,p),a,b,k,p)==route(reframe(s,a,b,k,p),image,p)
                    cases+=1
        # Best possible affine model, intercept chosen by the modal residual
        scores=[]
        for u,v in itertools.product(range(p),repeat=2):
            hist=Counter((a*b-u*a-v*b)%p for a,b in itertools.product(range(p),repeat=2))
            scores.append(max(hist.values()))
        bound=sum(math.gcd(a,p) for a in range(p))
        assert set(scores)=={bound}
        entry.update(automorphism_checks=cases,affine_max=bound,pairs=p*p)
        print(p,bound,p*p)
        data[str(p)]=entry
    Path('results.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
