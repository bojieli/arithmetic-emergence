"""Exact finite residue counts for the kinetic commutation obstruction."""
from routes import table
from itertools import product
from pathlib import Path
import json
def move(point,j,n):
    x,z=map(list,point);a=(j+1)%3;b=(j+2)%3
    z[a]=(z[a]+3*n*x[b])%5;z[b]=(z[b]-3*n*x[a])%5
    x[j]+=n
    return tuple(x),tuple(z)
def neighbors(point,step):
    return {move(point,j,d) for j,d in product(range(3),(-step,step))}
def paths(point,n,schedule,T):
    p=point;out=[]
    if schedule<2:
        for t in range(10):
            y,z=p[0][1:]
            q=T[((schedule*5+n+2)*10+t)*25+(y%5)*5+z%5]
            if q:p=move(p,(q-1)//2,1 if q%2==0 else -1)
            out.append(p)
    else:
        for i in (1,2):
            p=move(p,i,1);out.append(p)
            f=(-n*(p[0][i]-1)+2)%5-2
            for j in range(2):
                if j<abs(f):p=move(p,0,1 if f>0 else -1)
                out.append(p)
            p=move(p,i,-1);out.append(p)
            for j in range(2):
                if j<abs(f):p=move(p,0,-1 if f>0 else 1)
                out.append(p)
        for j in range(2):
            if j<abs(n):p=move(p,0,1 if n>0 else -1)
            out.append(p)
    return out
def audit():
    T=table();rows=[]
    a=((0,0,0),(0,0,0));N=neighbors(a,1)
    for x in N:
        assert not neighbors(x,1)&N
        for y in N-{x}: assert neighbors(x,1)&neighbors(y,1)=={a}
    for n,s in product((-2,-1,1,2),range(3)):
        L=14 if s==2 else 10;missing=[0]*L
        for x in product(range(5),repeat=3):
            p=x,(0,0,0);U=paths(p,n,s,T)
            for step in (1,5):
                graph=[paths(y,n,s,T) for y in neighbors(p,step)]
                for t,y in enumerate(U):
                    images={v[t] for v in graph}
                    assert len(images)==6
                    gap=len(images-neighbors(y,step))
                    if step==5:assert gap==0
                    else:missing[t]+=gap
        assert missing[-1]==0 and sum(missing)>0
        rows.append(dict(n=n,schedule=s,missing_by_layer=missing,
                integrated_defect_per_vertex=sum(missing)/125/16,mean_broken_fraction=sum(missing)/(125*6*L)))
    return rows
if __name__=='__main__':
    report=audit()
    for row in report:print(row)
    Path('defect.json').write_text(json.dumps(report,indent=1)+'\n')
