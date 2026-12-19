"""Integer proofs by finite enumeration of 1D returns and 2D transverse cycles."""
from itertools import product
from pathlib import Path
from routes import table
import json
def rings(R):
    # Generate each perimeter explicitly, independently of the GPU's closed form.
    seen={}
    for v in range(-R,R+1):
        d=abs(v);A=2*R+1-d;sgn=1 if v>=0 else -1
        loop=([(i,v) for i in range(-A,A)]+[(A,sgn*k) for k in range(d,A)]+
              [(i,sgn*A) for i in range(A,-A,-1)]+[(-A,sgn*k) for k in range(A,d,-1)])
        for i,p in enumerate(loop):
            assert p not in seen
            seen[p]=(v,loop[(i+1)%len(loop)],loop[i-1])
    for u,v in product(range(-74,76),repeat=2):
        q=abs(v);d=min(q,2*R+1-max(abs(u),q));side=-1 if v<0 else 1
        if d<0 or (d==0 and side<0):
            assert (u,v) not in seen
            continue
        assert seen[u,v][0]==side*d
        A=2*R+1-d
        for sign in (1,-1):
            s=sign*u
            if q==d and s<A:p=(u+sign,v)
            elif s==A and q<A:p=(u,v+side)
            elif q==A and s>-A:p=(u-sign,v)
            else:
                assert s==-A and q>d
                p=(u,v-side)
            assert seen[u,v][1 if sign>0 else 2]==p
    return dict(perimeters=2*R+1,total_positions=len(seen),max_coordinate=max(max(abs(u),abs(v)) for u,v in seen))
def residues():
    T=table();rows=[]
    for n,t in product((-2,-1,1,2),range(10)):
        S=T[((n+2)*10+t)*25:((n+2)*10+t+1)*25]
        axial=idle=length=diameter=0
        for p in range(25):
            y,z=divmod(p,5)
            if S[p]<=2:
                idle+=S[p]==0;axial+=S[p]>0
                continue
            start=y,z
            for k in range(1,26):
                h=S[(y%5)*5+z%5]
                assert 3<=h<=6
                y+=int(h==4)-int(h==3)
                z+=int(h==6)-int(h==5)
                diameter=max(diameter,abs(y-start[0]),abs(z-start[1]))
                if (y,z)==start:break
            else:raise AssertionError('unbounded transverse path')
            length=max(length,k)
        rows.append(dict(n=n,t=t,idle=idle,axial=axial,largest_transverse=length,extent=diameter))
    return rows
if __name__=='__main__':
    rows=residues()
    out=dict(layers=rows,max_extent=max(r['extent'] for r in rows),max_length=max(r['largest_transverse'] for r in rows),
             rings={R:rings(R) for R in (24,36)})
    Path('audit.json').write_text(json.dumps(out,indent=1)+'\n')
    print(out['max_extent'],out['max_length'],out['rings'])
