"""Search symmetric additive path-cost certificates by a small simplex. Verify any candidate by exact independent integer DP."""
from search import pools
import json,itertools,math
from pathlib import Path
from fractions import Fraction
from verify_bounds import least
def solve(A,b,c):
    T=[row+[v] for row,v in zip(A,b)]+[[-x for x in c]+[0]]
    m=len(A);n=len(c);B=list(range(n,n+m));N=list(range(n))
    for it in range(5000):
        z=[j for j in range(n) if T[m][j]<-1e-7]
        if not z:
            x=[0.]*n
            for i,j in enumerate(B):
                if j<n:x[j]=T[i][-1]
            print('iterations',it,'value',T[m][-1],flush=True)
            return x
        s=min(z,key=lambda j:T[m][j])
        r=min((i for i in range(m) if T[i][s]>1e-7),key=lambda i:(T[i][-1]/T[i][s],B[i]))
        B[r],N[s]=N[s],B[r]
        row=T[r];v=row[s]
        row=[x/v for x in row];row[s]=1/v
        for i in range(m+1):
            if i==r:continue
            a=T[i][s]
            if abs(a)<1e-13:continue
            T[i]=[x-a*y for x,y in zip(T[i],row)]
            T[i][s]=-a/v
        T[r]=row
    raise RuntimeError
def run(n,d):
    coords=list(itertools.product(range(5),repeat=2))
    def sym(x,y):return tuple(sorted(min(k%5,(-k)%5) for k in (x,y)))
    ids=sorted(set(sym(*v) for v in coords))
    def idx(x,y):return ids.index(sym(x,y))
    number=[sum(idx(*v)==i for v in coords) for i in range(6)]
    P=pools(n,d);L=6*(d//2)
    C=[0]*L+number;A=set()
    for i,(x,y) in enumerate(ids):
        for path in P[5*x+y]:
            row=[0]*(L+6);row[L+i]=1
            for t,(a,b) in enumerate(path[:-1]):
                row[min(t,d-2-t)*6+idx(x+a,y+b)]-=1
            A.add(tuple(row))
    A=[list(r) for r in sorted(A)]
    b=[1e-5*(.5+.5*math.sin(i)) for i in range(len(A))]
    for i in range(L):
        A.append([int(j==i) for j in range(L+6)]);b.append(1)
    for t in range(d-1):
        for j,count in enumerate(number):C[6*min(t,d-2-t)+j]-=count
    print(n,d,'rows',len(A),flush=True)
    x=solve(A,b,C)
    w=[Fraction(x[6*min(t,d-2-t)+idx(y,z)]).limit_denominator(1000) for t in range(d-1) for y,z in coords]
    w=[int((u-sum(w)/len(w))*math.lcm(*(v.denominator for v in w))*len(w)) for u in w]
    g=math.gcd(*w)
    if not g:return
    w=[u//g for u in w]
    margin=sum(least(n,d,w,y,z) for y,z in coords)
    if margin>0 and sum(w)==0:
        print('certificate',n,d,margin)
        Path('dual%d%d.json'%(n,d)).write_text(json.dumps(dict(n=n,d=d,w=w,margin=margin),indent=1)+'\n')
if __name__=='__main__':run(2,8)
