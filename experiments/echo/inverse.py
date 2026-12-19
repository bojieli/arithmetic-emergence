"""Recover path counts from time traces, then invariant counts using discrete characters."""
from echo import *
import random,itertools
from collections import Counter
def group():
    phi=(1+M.sqrt(5))/2
    q=set()
    for i in range(4):
        for s in (-1,1):q.add(tuple(s*int(i==j) for j in range(4)))
    for s in itertools.product([-.5,.5],repeat=4):q.add(s)
    for p in itertools.permutations(range(4)):
        if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2:continue
        for a,b,c in itertools.product([-.5,.5],repeat=3):
            v=(0,a,b*phi,c/phi)
            q.add(tuple(v[i] for i in p))
    assert len(q)==120
    def mul(x,y):
        a,b,c,d=x;e,f,g,h=y
        return a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e
    rnd=lambda x:tuple(round(t,9) for t in x)
    table=set(map(rnd,q))
    assert all(rnd(mul(x,y)) in table for x in q for y in q)
    assert Counter(round(30*M.acos(x[0])/pi) for x in q)==spaces['Poincare']
def recover(c):
    d=sum(c)
    return [round(sum(v*(k if i==0 else (-1)**(k-1)*k if i==30 else M.sin(pi*i*k/30)/M.sin(pi*i/30)) for i,v in enumerate(c))/d) for k in range(1,241+1)]
def main():
    group()
    rng=random.Random(573827)
    with open('traces.csv') as f:
        data=list(csv.reader(f));names=data.pop(0)[1:5];data=list(zip(*[list(map(float,row)) for row in data]))
    result={}
    for index in range(8):
        j=index%4+1;name=names[j-1];dual=index>=4
        shell=[]
        for i in range(31):
            window=list(range(max(0,400*i-148),400*i+149))
            template=[path(i,pi*data[0][n],80,6,mag=mag) for mag in range(1+dual) for n in window]
            samples=[data[j+4*mag][n] for mag in range(1+dual) for n in window]
            energy=M.fsum(x*x for x in template)
            amp=M.fsum(a*y for a,y in zip(template,samples))/energy
            shell.append((amp,1/M.sqrt(energy)))
        counts=[round(x) for x,_ in shell]
        assert counts==[spaces[name].get(i,0) for i in range(31)]
        m=recover(counts)
        assert m==[mult(name,k) for k in range(1,242)]
        stats={}
        for sigma in (.00001,.0001,.001,.01):
            # For iid Gaussian noise, the disjoint matched-filter projections are independent normals
            analytic=M.prod(M.erf(.5/(M.sqrt(2)*sigma*std)) for _,std in shell)
            wins=0
            for trial in range(5000):
                noisy=[round(a+sigma*s*rng.gauss(0,1)) for a,s in shell]
                wins+=noisy==counts
            stats[sigma]=[wins,analytic]
        result[name+("_dual" if dual else "")]=dict(counts=counts,order=sum(counts),max_roundoff=max(abs(x-round(x)) for x,_ in shell),worst_bin=max(range(31),key=lambda i:shell[i][1]),noise=stats,degree_multiplicities=m)
    print(result['Poincare']['noise'],result['Poincare']['worst_bin'])
    Path('inverse.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
