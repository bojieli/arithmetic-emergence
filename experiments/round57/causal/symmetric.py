"""Search for optimal layer counts under cyclic quarter-turn symmetry."""
from search import pools,moves
from bounds import product,move
from pathlib import Path
import json
def rot(x,y,k):
    for _ in range(k):x,y=-y,x
    return x%5,y%5
def orbit(x,y):return min(rot(x,y,k) for k in range(4))
def rotated(letters,k):
    answer=''
    for l in letters:
        i,n=moves[int(l)]
        for _ in range(k):
            if i==1:i,n=2,n
            elif i==2:i,n=1,-n
        answer+=str(moves.index((i,n)))
    return answer
def solve(n,d):
    P=pools(n,d)
    reps=sorted({orbit(y,z) for y,z in product(range(5),repeat=2)})
    ways={}
    for y,z in reps[1:]:
        for path,letters in P[5*y+z].items():
            seq=tuple(orbit(y+a,z+b) for a,b in path)
            if (0,0) in seq:continue
            mask=sum(1<<(6*t+reps.index(q)-1) for t,q in enumerate(seq))
            ways[mask]=(y,z,letters)
    print('symmetry classes',n,d,len(ways),flush=True)
    choices=list(ways)
    def rec(left,masks):
        if left==0:return []
        rows=[[] for i in range(6*d)]
        for mask in masks:
            mm=mask
            while mm:
                b=mm&-mm;rows[b.bit_length()-1].append(mask);mm-=b
        row=min((row for i,row in enumerate(rows) if left>>i&1),key=len)
        for mask in row:
            suffix=rec(left^mask,[a for a in masks if not (a&mask)])
            if suffix is not None:return [mask]+suffix
        return None
    sol=rec((1<<(d*6))-1,choices)
    if not sol:return None
    routes={0:'2'*n+'0'*(d-n)}
    for m in sol:
        y,z,s=ways[m]
        for k in range(4):
            a,b=rot(y,z,k)
            routes[5*a+b]=rotated(s,k)
    assert len(routes)==25
    return [routes[i] for i in range(25)]
def verify(n,paths):
    d=len(paths[0]);seen=[set() for _ in range(d)]
    for i,s in enumerate(paths):
        y,z=divmod(i,5);initial=((0,y,z),(1,2,3));v=initial
        for t,l in enumerate(s):
            v=move(v,*moves[int(l)])
            seen[t].add((v[0][1]%5,v[0][2]%5))
        assert v==move(initial,0,n,True)
    assert all(len(s)==25 for s in seen)
if __name__=='__main__':
    data=[]
    for n,d in ((2,8),(1,9)):
        ans=solve(n,d);print(n,d,ans,flush=True)
        if ans:verify(n,ans)
        data.append(dict(n=n,depth=d,paths=ans))
    Path('symmetric.json').write_text(json.dumps(data,indent=1)+'\n')
    p=solve(2,10)
    verify(2,p)
    Path('double10.json').write_text(json.dumps(p,indent=1)+'\n')
