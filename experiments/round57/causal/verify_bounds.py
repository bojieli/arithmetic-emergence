"""Dynamic-programming verification of the congestion dual for a full torus."""
from pathlib import Path
from itertools import product
import json
def least(n,d,w,y,z):
    # Direct simulation of paths in physical coordinates, no route symmetry assumptions.
    start=(0,y,z,0,0,0)
    goal=(n,y,z,0,(-3*n*z)%5,(3*n*y)%5)
    table={start:0}
    for t in range(1,d+1):
        nxt={}
        for (i,j,k,r,s,u),cost in table.items():
            for a,b,c in ((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
                I=i+a;J=j+b;K=k+c
                if abs(I-n)+abs(J-y)+abs(K-z)>d-t:continue
                key=I,J,K,(r+3*(j*c-k*b))%5,(s+3*(k*a-i*c))%5,(u+3*(i*b-j*a))%5
                value=cost+(w[(t-1)*25+(J%5)*5+K%5] if t<d else 0)
                if value<nxt.get(key,10**9):nxt[key]=value
        table=nxt
    return table[goal]
def verify():
    checks=[]
    for row in json.loads(Path('witness.json').read_text())+[json.loads(Path('dual28.json').read_text())]:
        if row is None:continue
        n,d,w=row['n'],row['d'],row['w']
        assert sum(w)==0 and len(w)==25*(d-1) and all(isinstance(v,int) for v in w)
        mins=[least(n,d,w,y,z) for y,z in product(range(5),repeat=2)]
        assert sum(mins)==row['margin']>0
        checks.append(dict(n=n,excluded_depth=d,minimum_cost=sum(mins),per_class=mins))
    return checks
def schedules():
    from symmetric import verify as check_positive
    from search import moves
    from bounds import move
    out=[]
    for n,filename in ((1,'symmetric.json'),(2,'double10.json')):
        data=json.loads(Path(filename).read_text())
        paths=data[1]['paths'] if n==1 else data
        check_positive(n,paths)
        for axis in range(3):
            for sign in (1,-1):
                layers=[set() for _ in range(len(paths[0]))]
                for i,letters in enumerate(paths):
                    x=[4,4,4];x[(axis+1)%3],x[(axis+2)%3]=divmod(i,5)
                    v=initial=(tuple(x),(3,4,2))
                    for t,s in enumerate(letters if sign>0 else letters[::-1]):
                        j,step=moves[int(s)]
                        v=move(v,(j+axis)%3,sign*step)
                        layers[t].add(tuple(v[0][(axis+k)%3]%5 for k in (1,2)))
                    assert v==move(initial,axis,n*sign,True)
                assert all(len(q)==25 for q in layers)
        out.append(dict(power=n,depth=len(paths[0]),source=filename))
    return out
if __name__=='__main__':print(verify(),schedules())
