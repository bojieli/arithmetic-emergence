"""Exact integer counterexamples and invariance of neutral sums in scaled quadratures."""
from pathlib import Path
import itertools,json
N=125
def moments(rows):
    A=B=C=D=0
    for row in rows:
        x=sum(q for q,p in row);y=sum(p for q,p in row);w=x*x+y*y
        A+=x;B+=y;C+=w*x;D+=w*y
    return [A,B],[C,D]
def test():
    rows=[[(1,0)]*N,[(0,1)]*N,[(0,0)]*N]
    one,three=moments(rows)
    checks=0
    for perm in itertools.permutations(range(3)):
        for k in range(N):
            transformed=[rows[j][k:]+rows[j][:k] for j in perm]
            assert moments(transformed)==(one,three)
            checks+=1
    before=sorted(z for row in rows for z in row)
    altered=[row.copy() for row in rows]
    altered[0][:62],altered[2][:62]=altered[2][:62],altered[0][:62]
    assert sorted(z for row in altered for z in row)==before
    assert moments(altered)[0]==one and moments(altered)[1]!=three
    assert moments(altered)[1][0]*three[1]!=moments(altered)[1][1]*three[0]
    invert=[[(-x,-y) for x,y in row] for row in rows]
    assert all(x*x+y*y==s*s+t*t for l,r in zip(rows,invert) for (x,y),(s,t) in zip(l,r))
    assert moments(invert)==tuple([ -v for v in part] for part in (one,three))
    # Nonuniform hidden entries, many independent cyclic shifts.
    heterogeneous=[[((j*k+7)%13-6,(2*j+5*k)%7-3) for k in range(N)] for j in range(5)]
    for a,b in itertools.product(range(N),range(5)):
        shifted=[]
        for j in range(5):
            row=heterogeneous[(b+j)%5];h=(j*a+2*b)%N
            shifted.append(row[h:]+row[:h])
        assert moments(shifted)==moments(heterogeneous)
        checks+=1
    return dict(denominators=[N,N**3],checks=checks,initial=[one,three],partial_swap=moments(altered),inverted=moments(invert))
if __name__=='__main__':
    out=test();print(out);Path('representation.json').write_text(json.dumps(out,indent=1)+'\n')
