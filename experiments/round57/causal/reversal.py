"""Search paired transverse itineraries related by central inversion and time reversal."""
from search import pools,moves
from symmetric import verify
from pathlib import Path
import json
def solve():
    P=pools(2,9)
    reps=[(y,z) for y in range(5) for z in range(5) if (y,z)<=(-y%5,-z%5)]
    choices={}
    for slot,(y,z) in enumerate(reps):
        for path,s in P[5*y+z].items():
            pts=[((a+y)%5,(b+z)%5) for a,b in path[:-1]]
            inv=[((-a)%5,(-b)%5) for a,b in pts[::-1]]
            if slot==0 and pts!=inv:continue
            if slot and any(i==j for i,j in zip(pts,inv)):continue
            keys=[slot]+[13+t*25+5*y0+z0 for L in ([pts,inv] if slot else [pts]) for t,(y0,z0) in enumerate(L[:4])]
            choices[tuple(sorted(keys))]=(y,z,s)
    print('candidates',len(choices),flush=True)
    cols=[0]*113
    keys=list(choices.keys())
    for k,key in enumerate(keys):
        for i in key:cols[i]|=1<<k
    steps=0
    def cover(live,cands):
        nonlocal steps
        steps+=1
        if steps>=1000000:raise RuntimeError('depth budget')
        if not live:return []
        c=min(live,key=lambda i:(cols[i]&cands).bit_count())
        bits=cols[c]&cands
        while bits:
            bit=bits&-bits;bits-=bit;k=bit.bit_length()-1
            bad=0
            for j in keys[k]:bad|=cols[j]
            r=cover(live-set(keys[k]),cands&~bad)
            if r is not None:return [choices[keys[k]]]+r
    answer=cover(set(range(len(cols))),(1<<len(keys))-1)
    print('steps',steps,flush=True)
    if answer:
        paths=['']*25
        for y,z,s in answer:
            paths[5*y+z]=s
            if y or z:paths[5*((-y)%5)+(-z)%5]=s[::-1]
        verify(2,paths)
        return paths
if __name__=='__main__':
    p=solve()
    if p:Path('double9.json').write_text(json.dumps(p,indent=1)+'\n')
    print(p)
