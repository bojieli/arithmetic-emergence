from fractions import Fraction as F
from itertools import combinations

def solve(rows,rhs):
    work=[list(map(F,(*r,z))) for r,z in zip(rows,rhs)]
    for i in range(3):
        p=next((j for j in range(i,3) if work[j][i]),None)
        if p is None:return
        work[i],work[p]=work[p],work[i]
        work[i]=[x/work[i][i] for x in work[i]]
        for j in range(3):
            if j==i:continue
            work[j]=[x-work[j][i]*y for x,y in zip(work[j],work[i])]
    return [x[-1] for x in work]

def values(point):
    r=sum(x*x for x in point)
    return 1,r,5*sum(x**4 for x in point)-3*r*r

def points(maximum):
    for a in range(maximum+1):
        for b in range(a+1):
            for c in range(b+1):
                if (a+b+c)%2:yield a,b,c

def optimize(catalog):
    best=None
    for support in combinations(catalog,3):
        X=[values(p) for p in support]
        w=solve(zip(*X),[1,F(101,5),0])
        if not w or min(w)<0:continue
        v=sum(y[1]**2*b for y,b in zip(X,w))
        if best is None or v<best[0]:best=(v,support,w,solve(X,[r[1]**2 for r in X]))
    return best

if __name__=='__main__':
    v,points3,w,d=optimize(list(points(5)))
    print(v,points3,w,d)
    print('B',float(v/100**2*16/120*F(15,2)))
    print('violations',[p for p in points(10) if values(p)[1]**2<sum(x*k for x,k in zip(values(p),d))])
