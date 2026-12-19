"""Geometric obstruction for repeating a single transverse mode across a full box."""
from math import sqrt,pi
import gzip,json
from pathlib import Path
def geometry(write=True):
    N=960;R=160;period=5
    matrix=[[sum(x*x+y*y<=R*R for x in range(-R+i,R+1,period) for y in range(-R+j,R+1,period)) for i in range(5)]for j in range(5)]
    assert sum(map(sum,matrix))==sum(2*int(sqrt(R*R-x*x))+1 for x in range(-R,R+1))
    upper=max(map(max,matrix))/(N*N)
    lower=lambda p:(sqrt(1-p)-sqrt(p))/sqrt(2.)
    result=dict(count=matrix,disk_limit=upper,position_free=pi*(4+sqrt(2)*.125/2)**2/120**2,minimum_norm_change=lower(upper),studies={})
    for study,num in [(177,5),(178,25)]:
        cases=[json.loads(row) for row in gzip.open(f'../../round{study}/feedback/data.gz')]
        assert len(cases)==num
        sample={}
        for t in (29.4,30.3,38.4,39.3):
            vals=[]
            for a,b,seed,mask,g,start,branches in cases:
                assert len(branches)==3
                for record in ([start] if t<34.5 else [rec for answer,rec in branches]):
                    rows=[v for v in record if abs(v[0]-t)<1e-8]
                    assert len(rows)==1 and len(rows[0])==27
                    vals.append(rows[0][5:7])
            q,i=zip(*vals);bound=upper*max(i)
            sample[t]=dict(count=len(q),charge=[min(q),max(q)],projected=[min(i),max(i)],max_repeated_ball=bound,min_norm_change=lower(bound))
        result['studies'][study]=sample
    if write:Path('geometry.json').write_text(json.dumps(result,indent=1)+'\n')
    return result
if __name__=='__main__':
    r=geometry();print(r['disk_limit'],r['minimum_norm_change'])
    for j,v in r['studies'].items():print(j,v[39.3])
