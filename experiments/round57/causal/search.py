"""Explore whether minimum per-particle graph distances admit simultaneous translation-invariant routes."""
from bounds import move,origin_target,product
from functools import lru_cache
from collections import Counter
from pathlib import Path
import json
moves=[(0,0)]+list(product(range(3),(-1,1)))
O=((0,0,0),(0,0,0))
def pools(n,depth):
    targets={origin_target((0,i,j),n):5*i+j for i,j in product(range(5),repeat=2)}
    paths=[{} for _ in range(25)]
    goal=(n,0,0)
    def walk(s,h,chain,letters):
        x,z=s
        if sum(abs(a-b) for a,b in zip(x,goal))>h:return
        if not h:
            if s in targets:
                i=targets[s];paths[i].setdefault(chain,letters)
            return
        for k,(j,d) in enumerate(moves):
            end=move(s,j,d)
            walk(end,h-1,chain+((end[0][1],end[0][2]),),letters+str(k))
    walk(O,depth,(),'')
    return paths
def cover(n,depth,cutoff=200000):
    paths=pools(n,depth)
    cand=[]
    for i,ways in enumerate(paths):
        y,z=divmod(i,5)
        for path,letters in ways.items():
            cells=[i]+[25*(t+1)+((y+a)%5)*5+((z+b)%5) for t,(a,b) in enumerate(path[:-1])]
            cand.append((i,letters,cells))
    columns=[0]*(25*depth)
    for x,(_,_,cells) in enumerate(cand):
        for c in cells:columns[c]|=1<<x
    # Candidates chosen for one column are incompatible with all others that visit any of its cells.
    memo={}
    visited=0
    def solve(left,cands):
        nonlocal visited
        visited+=1
        if visited>cutoff:raise TimeoutError
        if not left:return []
        best=min(left,key=lambda k:(columns[k]&cands).bit_count())
        opts=columns[best]&cands
        while opts:
            m=opts&-opts;opts^=m;k=m.bit_length()-1
            i,letters,cells=cand[k]
            if k not in memo:
                forbidden=0
                for cell in cells:forbidden|=columns[cell]
                memo[k]=forbidden
            hit=solve(left-set(cells),cands&~memo[k])
            if hit is not None:return [(i,letters)]+hit
        return None
    try:
        answer=solve(set(range(len(columns))),(1<<len(cand))-1)
        status='found' if answer else 'no'
    except TimeoutError:
        answer=None;status='budget'
    print(n,depth,status,'visited',visited,'candidates',len(cand),flush=True)
    return dict(n=n,depth=depth,status=status,visited=visited,candidates=len(cand),answer=sorted(answer) if answer else None)
if __name__=='__main__':
    results=[]
    for n,d in ((2,6),(1,7)):
        z=cover(n,d);results.append(z)
        if z['status']=='no':results.append(cover(n,d+1))
    Path('search.json').write_text(json.dumps(results,indent=1)+'\n')
