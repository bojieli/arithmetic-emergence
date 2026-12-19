"""Independent integer stencil and permutation audit on a small periodic box."""
import json
from pathlib import Path
from itertools import product
from routes import table
P=5;M=15;ctr=(14,0,6)
def dist(x):return sum(((u-c+M//2)%M-M//2)**2 for u,c in zip(x,ctr))
def advance(x,j,n):
    y=list(x);y[j]=(y[j]+n)%M
    return tuple(y)
def shift(x,j,n):
    u=[0]*3
    i,k=(j+1)%3,(j+2)%3
    u[i]=3*n*x[k]%P;u[k]=-3*n*x[i]%P
    return tuple(u)
def plus(z,w):return tuple((x+y)%P for x,y in zip(z,w))
def code(x):return (x[0]*M+x[1])*M+x[2]
def verify():
    T=table();radii=(2,4,6);box=list(product(range(M),repeat=3))
    matrices=0;max_reflect=0;max_moves=0
    for axis,n,stage in product(range(3),(-2,-1,1,2),range(10)):
        f={}
        for x in box:
            d=T[((n+2)*10+stage)*25+5*(x[(axis+1)%3]%5)+x[(axis+2)%3]%5]
            j=axis if not d else (axis+(d-1)//2)%3
            s=0 if not d else 1 if d%2==0 else -1
            f[x]=(advance(x,j,s),shift(x,j,s))
        assert len(set(y for y,_ in f.values()))==M**3
        for radius in radii:
            A={x for x in box if dist(x)<=radius**2}
            # Track pairs (destination,additive counter change) after disjoint exchanges.
            g={(i,x):((i,x),(0,0,0)) for i in (0,1) for x in box}
            reflected=moves=0
            for x in A:
                y,w=f[x]
                if y in A:
                    assert g[0,x][0]==(0,x) and g[1,y][0]==(1,y)
                    g[0,x]=(1,y),w
                    g[1,y]=(0,x),tuple(-k%P for k in w)
                    moves+=(x!=y)
                else:reflected+=1
            g={src:((i^(y in A),y),w) for src,((i,y),w) in g.items()}
            assert set(t for t,_ in g.values())==set(g)
            assert sum(a!=b for (a,x),((b,y),w) in g.items())==2*reflected
            assert sum(x!=y for (a,x),((b,y),w) in g.items())==2*moves
            for x in box:
                y,w=f[x]
                if x in A and y in A:
                    assert g[0,x]==((0,y),w)
                    assert g[1,y][0]==(1,x) and plus(w,g[1,y][1])==(0,0,0)
                elif x in A:
                    assert g[0,x]==((1,x),(0,0,0))
                else:
                    assert all(g[i,x]==((i,x),(0,0,0)) for i in (0,1))
            matrices+=1;max_reflect=max(max_reflect,reflected);max_moves=max(max_moves,moves)
    return dict(layers=matrices,max_reflected=max_reflect,max_moves=max_moves)
def cut():
    T=table()
    patterns=[T[((2+2)*10+i)*25:((2+2)*10+i+1)*25] for i in range(10)]
    flux=[S.count(2)-S.count(1) for S in patterns]
    assert max(flux)==16 and sum(flux)==50
    S=patterns[2];assert S.count(1)==0
    def disk(r):
        return [(y,z) for y in range(-r,r+1) for z in range(-r,r+1) if 1+y*y+z*z<=r*r]
    bounds=[]
    for r in (30,35,40,50,55,60):
        core=disk(r)
        counts=[sum(S[5*((u+y)%5)+(v+z)%5]==2 for y,z in core) for u,v in product(range(5),repeat=2)]
        lo=hi=r
        while len(disk(lo))-len(core)<min(counts):lo+=1
        while len(disk(hi))-len(core)<max(counts):hi+=1
        bounds.append(dict(core_radius_cells=r,core_ports=len(core),min_flux=min(counts),max_flux=max(counts),
                           minimum_support_best_phase=lo,minimum_support_worst_phase=hi))
    return dict(double_flux=flux,bounds=bounds)
if __name__=='__main__':
    out=dict(width=M,center=ctr,permutations=verify(),cut=cut())
    Path('audit.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
