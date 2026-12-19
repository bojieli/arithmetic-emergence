"""Exact return records. Python 3.10+ stdlib."""
from math import comb,isqrt,erfc,dist
from collections import defaultdict
from pathlib import Path
import json

N=48
P=N*N//16
def horizon(p):
    return 2*(isqrt(4*p-1)+1)
def fourparts(D):
    c=[1]+[0]*D
    for i in range(1,D+1):
        for _ in range(4):
            for j in range(i,D+1):
                c[j]+=c[j-i]
    return c
parts=fourparts(N)
def excess(p):
    n=horizon(p)
    h=n//2
    return 2*n*sum(parts[a*(h-a)-p] for a in range(1,h) if a*(h-a)>=p)
def walks():
    # Planar lift, retaining signed algebraic area.
    v={(0,0,0):1}
    out=[]
    for n in range(N+1):
        out.append({z:c for (x,y,z),c in v.items() if x==y==0})
        w=defaultdict(int)
        for (x,y,z),c in v.items():
            for a,b,t in ((x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x)):
                if abs(a)+abs(b)<N-n:
                    w[a,b,t]+=c
        v=w
    return out
def moments(areas,p):
    u=[sum(c for z,c in col.items() if z==0 or (p and z%p==0)) for col in areas]
    return [sum(comb(n,j)*comb(j,j//2)*u[n-j] for j in range(0,n+1,2)) for n in range(N+1)]
def cheb(m):
    # Numerators, denominator 6^n.
    a,b=[1],[0,1]
    out=[1,m[1]]
    for n in range(2,len(m)):
        a,b=b,[2*i-36*j for i,j in zip([0]+b,a+[0,0])]
        out.append(sum(x*y for x,y in zip(b,m)))
    return out
def check_direct(p,end):
    # Independent space-time propagation on quotient with W included.
    a,b={}, {(0,0,0,0):1}
    result=[1]
    for n in range(1,end+1):
        w=defaultdict(int)
        for (x,y,z,s),c in b.items():
            for key in ((x+1,y,z,s),(x-1,y,z,s),(x,y+1,(z+x)%p,s),
                        (x,y-1,(z-x)%p,s),(x,y,z,s+1),(x,y,z,s-1)):
                w[key]+=c*(1 if n==1 else 2)
        for key,c in a.items():
            w[key]-=36*c
        a,b=b,w
        result.append(b.get((0,0,0,0),0))
    return result
def factors(p):
    ans=[]
    k=2
    while k*k<=p:
        while p%k==0:
            p//=k
            ans.append(k)
        k+=1
    return ans+([p] if p>1 else [])
def main():
    areas=walks()
    m=[moments(areas,p) for p in range(P+1)]
    t=[cheb(row) for row in m]
    for p in range(1,11):
        assert check_direct(p,14)==t[p][:15]
    code={(horizon(p),excess(p)):p for p in range(1,P+1)}
    assert len(code)==P
    records=[]
    for p in range(1,P+1):
        n=next(j for j in range(N+1) if t[p][j]!=t[0][j])
        u,r=divmod(t[p][n]-t[0][n],2**(n-1))
        assert not r and u==m[p][n]-m[0][n]
        decoded=code[n,u]
        assert decoded==p
        records.append(dict(period=p,tick=n,extra_walks=u,decoded_factors=factors(decoded),
                            wave_excess=u*2**(n-1)/6**n))
    pairs=[]
    for p,q in [(5,6),(15,16),(35,36),(63,64),(99,100),(143,144)]:
        h=horizon(q)
        for end in sorted({h,N}):
            d=dist([(x-y)/6**n for n,(x,y) in enumerate(zip(t[p][:end+1],t[q]))],[0]*(end+1))
            pairs.append(dict(p=p,q=q,end=end,l2=d,error_sigma_1e_6=0.5*erfc(d/(8**0.5*1.e-6))))
    data=dict(max_tick=N,periods=P,direct_checks=150,records=records,pairs=pairs)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
    for row in pairs: print(row)
if __name__=='__main__':
    main()
