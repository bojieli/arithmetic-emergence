"""Source and probe subtraction, plus an explicitly coupled sensitivity control."""
from order.order import geometry
import json
from pathlib import Path
q=7
G=geometry(q)
n=len(G)
def run(A,P,g):
    # integer wave scaled by 4^32. Source and probe start as displacements with zero previous frame.
    scale=4**32
    a=[0]*n
    a[0]=A*scale
    a[2*q*q]=P*scale
    b=[0]*n
    out=[a]
    for t in range(32):
        s=[sum(a[j] for j in G[i])-g*a[i]*(i==0) for i in range(n)]
        assert all(v%4==0 for v in s)
        b,a=a,[x-y+z//4 for x,y,z in zip(a,b,s)]
        out.append(a)
    return out
base=run(0,1,0)
rows=[]
for control in [False,True]:
    for A in [0,1,2,4,8,16]:
        g=int(control and A>0)
        both,source=run(A,1,g),run(A,0,g)
        diffs=[max(abs(x-y-z) for x,y,z in zip(a,b,c)) for a,b,c in zip(both,source,base)]
        first=next((i for i,v in enumerate(diffs) if v),None)
        assert first==(3 if g else None)
        rows.append(dict(A=A,source_energy=A*A/2,inserted_defect=g,first_change=first,max_abs=max(diffs)/4**32))
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
