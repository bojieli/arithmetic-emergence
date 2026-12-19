"""Exact loop enumeration and low-frequency plane wave checks."""
import math, cmath, json
from collections import Counter
from pathlib import Path
def perimeter(p):
    return 2*(1+math.isqrt(4*p-1))
def optimal(p):
    h=perimeter(p)//2;a,b=h//2,h-h//2
    loss=a*b-p
    assert 0<=loss<a
    if loss==0:return 'X'*a+'Y'*b+'x'*a+'y'*b
    return 'X'*a+'Y'*(b-1)+'x'*loss+'Y'+'x'*(a-loss)+'y'*b
def yterms(word):
    x=y=0; cols=Counter()
    for c in word:
        if c=='X':x+=1
        elif c=='x':x-=1
        else:
            delta=1 if c=='Y' else -1
            cols[x]+=delta;y+=delta
    assert x==y==0
    return cols
def moment(v,n):return sum(x**n*j for x,j in v.items())
def response(cols,k):
    return abs(sum(j*cmath.exp(1j*k*x) for x,j in cols.items()))
def run():
    dp=Counter({(0,0,0):1});first={}
    for n in range(1,41):
        nxt=Counter()
        for (x,y,z),v in dp.items():
            for d in [-1,1]:
                nxt[x+d,y,z]+=v;nxt[x,y+d,z+d*x]+=v
        dp={k:v for k,v in nxt.items() if abs(k[0])+abs(k[1])<=40-n}
        if n<=20:assert sum(dp.values())==4**n
        for (x,y,z),v in dp.items():
            if x==0 and y==0 and z and abs(z)<=100:
                for p in range(1,abs(z)+1):
                    if z%p==0:first.setdefault(p,[n,0])
                    if z%p==0 and first[p][0]==n:first[p][1]+=v
    assert len(first)==100 and all(n==perimeter(p) for p,(n,_) in first.items())
    # XY plaquette and opposite copy shifted by X. Adjacent inverse letters allowed.
    short=yterms('XYxyX YXyx x'.replace(' ',''))
    assert moment(short,0)==moment(short,1)==0 and abs(moment(short,2))==2
    output={}
    for p in [1,2,3,4,5,7,10,16,31,64,100,101,256,1024,4096,16384]:
        loop=optimal(p)
        assert len(loop)==perimeter(p)
        C=yterms(loop);assert moment(C,1)==p
        rows=[]
        for lam in [8,32,128,512,2048,8192]:
            k=2*math.pi/lam;s=2*math.sin(k/2)
            bare=response(short,k)/s
            assert abs(bare-s)<1e-9
            normalized=response(C,k)/(p*s)
            rows.append([lam,bare,normalized,math.hypot(bare,normalized)])
        output[p]=dict(length=len(loop),responses=rows)
        if p in [5,64,100,4096]:print(p,first.get(p),rows)
    Path('results.json').write_text(json.dumps(dict(first=first,checks=output),indent=2)+'\n')
if __name__=='__main__':run()
