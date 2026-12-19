"""Exact graph distance lower bounds and verification of controlled itineraries."""
from itertools import product
from collections import Counter
from pathlib import Path
import json
def move(v,j,n,left=False):
    x,z=map(list,v)
    a=(j+1)%3;b=(j+2)%3
    s=(-3 if left else 3)*n
    z[a]=(z[a]+s*x[b])%5;z[b]=(z[b]-s*x[a])%5;x[j]+=n
    return tuple(x),tuple(z)
def center(n):return (n+2)%5-2
def route(v,j,n):
    if n==0:return [v]*14
    L=[]
    for i in ((j+1)%3,(j+2)%3):
        v=move(v,i,1);L.append(v)
        for t in range(2):
            f=center(-n*(v[0][i]-1))
            v=move(v,j, (1 if f>0 else -1)*int(t<abs(f)));L.append(v)
        v=move(v,i,-1);L.append(v)
        for t in range(2):
            f=center(-n*v[0][i])
            v=move(v,j, (-1 if f>0 else 1)*int(t<abs(f)));L.append(v)
    for t in range(2):
        v=move(v,j,(1 if n>0 else -1)*int(t<abs(n)));L.append(v)
    return L
def origin_target(x,n):
    # Right displacement needed to reach the left-shifted point.
    _,z=move((x,(0,0,0)),0,n,True)
    return (n,0,0),tuple((2*t)%5 for t in z)
def bfs():
    goals={origin_target(x,n) for x in product(range(5),repeat=3) for n in (1,2)}
    o=((0,0,0),(0,0,0));D={o:0};front={o};d=0
    while not goals<=D.keys():
        d+=1;next_layer=set()
        for v in front:
            for j,n in product(range(3),(-1,1)):
                w=move(v,j,n)
                if w not in D:D[w]=d;next_layer.add(w)
        front=next_layer
    return {n:dict(sorted(Counter(D[origin_target((0,y,z),n)] for y,z in product(range(5),repeat=2)).items())) for n in (1,2)}
def audit():
    count=0;largest=0
    for j,n in product(range(3),range(-2,3)):
        images=[set() for _ in range(14)]
        for x in product(range(5),repeat=3):
            start=(x,(2,4,0));path=route(start,j,n)
            assert path[-1]==move(start,j,n,True)
            for i,v in enumerate(path):
                images[i].add(tuple(u%5 for u in v[0]))
                prev=start if not i else path[i-1]
                assert sum(abs(a-b) for a,b in zip(prev[0],v[0]))<=1
                largest=max(largest,sum(abs(a-b) for a,b in zip(start[0],v[0])))
            count+=1
        assert all(len(s)==125 for s in images)
    return dict(cases=count,depth=14,peak_L1_displacement=largest,minimum_depth_histogram=bfs())
if __name__=='__main__':
    out=audit();print(out);Path('bounds.json').write_text(json.dumps(out,indent=1)+'\n')
