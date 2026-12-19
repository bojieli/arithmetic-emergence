"""Exact ancillary controller check with no reflections."""
from routes import table
from itertools import product
from pathlib import Path
import json
def bulk(n):
    T=table();inverse=[]
    for s in range(10):
        f={}
        for i,d in enumerate(T[((n+2)*10+s)*25:((n+2)*10+s+1)*25]):
            j,k=divmod(i,5)
            q=0 if not d else (-1)**d
            axis=(d-1)//2 if d else 0
            f[(j+q*(axis==1))%5,(k+q*(axis==2))%5]=axis,-q
        assert len(f)==25
        inverse.append(f)
    rows=[]
    for a,b in product(range(5),repeat=2):
        r=[0,a,b];u=[0]*3
        for f in inverse:
            j,m=f[r[1]%5,r[2]%5]
            v,w=(j+1)%3,(j+2)%3
            u[v]+=3*m*r[w];u[w]-=3*m*r[v]
            r[j]+=m
        rows.append(dict(residue=[a,b],position_error=[r[0]+n,r[1]-a,r[2]-b],
                    central_error=[v%5 for v in (u[0],u[1]-3*n*b,u[2]+3*n*a)]))
    hits=sum(not any(k['position_error']+k['central_error']) for k in rows)
    assert hits==(1 if abs(n)==2 else 25)
    return dict(power=n,exact=hits,cases=rows)
if __name__=='__main__':
    Path('bulk.json').write_text(json.dumps([bulk(n) for n in (-2,-1,1,2)],indent=1)+'\n')
