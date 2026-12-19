"""Integer certificate of the background symmetry and centered stencils."""
from itertools import product
from collections import Counter
from pathlib import Path
import json
N=2560
def center(x):return (x+N//2)%N-N//2
def odd(x):return center(x) if center(x)!=-N//2 else 0
for x in range(N):
    assert center(-x)**2==center(x)**2 and odd(-x)==-odd(x)
def act(g,x,y):
    swap,a,b=g
    return (a*y,b*x) if swap else (a*x,b*y)
def stencil(g,S,sign):
    assert {act(g,*k):sign*v for k,v in S.items()}==S
def tensor(u,v):
    return {(x,y):m*n for x,m in u.items() for y,n in v.items()}
edges=[{(x,y):1 for x,y in ((j,0),(-j,0),(0,j),(0,-j))} for j in (1,5)]
group=list(product((0,1),(-1,1),(-1,1)))
checks=[]
for swap,a,b in group:
    g=(swap,a,b)
    det=(-1)**swap*a*b
    # The two odd factors yield a*b. The difference of even squares changes
    # sign exactly when the axes are interchanged.
    assert det==a*b*(1-2*swap)
    for S in edges:stencil(g,S,1)
    # Check images of each basis vector and fixed-line generators.
    if det==-1:
        fixed=[(x,y) for x,y in [(1,0),(0,1),(1,1),(1,-1)] if act(g,x,y)==(x,y)]
        assert len(fixed)==1
        checks.append(fixed[0])
assert len(set(checks))==4
stencils=[{0:1},{1:1,-1:-1},{-1:1,0:-2,1:1},{-2:-1,-1:2,1:-2,2:1}]
witnesses=[]
for i in range(4):
 for j in range(4-i):
    # An even derivative under one axis flip, or the symmetric mixed derivative.
    g=(0,-1,1) if i%2==0 else (0,1,-1) if j%2==0 else (1,1,1)
    assert (-1)**g[0]*g[1]*g[2]==-1
    stencil(g,tensor(stencils[i],stencils[j]),1)
    witnesses.append(dict(x_order=i,w_order=j,reflection=g))
out=dict(N=N,odd_parity_inputs=N,group_order=len(group),directed_stencils=[1,5],
         line_generators=checks,derivatives=witnesses)
Path('certified.json').write_text(json.dumps(out,indent=2)+'\n')
print('Certified all',len(witnesses),'centered stencils and four symmetry lines.')
