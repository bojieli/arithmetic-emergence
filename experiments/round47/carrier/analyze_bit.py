"""Decode an independent ±.003 launch against a +.01 finite-field reference."""
import math,json,hashlib
from pathlib import Path
sha={};runs={}
for s,eps in [('amp10',10),('amp3',3),('bit10',10),('bit3',3),('bit-3',-3)]:
    file=Path(s+'.txt')
    sha[s]=hashlib.sha256(file.read_bytes()).hexdigest()
    for row in file.read_text().splitlines():
        m,n,v,t,*y=map(float,row.split())
        r=runs.setdefault((m,n,v,eps),[])
        assert t==len(r) and all(map(math.isfinite,y))
        r.append(y)
rows=[]
for m,n in ((40,241),(80,481)):
    for v in (0,.4,.6):
        ref=runs[m,n,v,10]
        assert len(ref)==721
        for sign in (1,-1):
            obs=runs[m,n,v,sign*3]
            assert len(obs)==721
            # Sign only enters scoring. The sign of raw dot product is the decoded bit.
            margin=[sign*x[7]*math.cos(x[6]-r[6]) for x,r in zip(obs,ref)]
            assert abs(margin[0] - obs[0][7])<1e-10 and margin[0]>.99
            row=dict(m=m,n=n,v=v,sign=sign,
                first_error=next((t for t,d in enumerate(margin) if d<=0),None),
                first_below_margin=next((t for t,d in enumerate(margin) if d<=.1),None),windows={})
            for a,b in ((1,120),(121,240),(241,480),(481,720),(1,720)):
                d=margin[a:b+1]
                row['windows'][f'{a}-{b}']=dict(samples=len(d),correct=sum(x>0 for x in d),
                    robust=sum(x>.1 for x in d),minimum=min(d),mean=sum(d)/len(d),
                    min_ref_amp=min(r[7] for r in ref[a:b+1]),min_test_amp=min(r[7] for r in obs[a:b+1]),
                    max_center_difference=max(abs(x[0]-r[0]) for x,r in zip(obs[a:b+1],ref[a:b+1])))
            # No reference trajectory after t=120. Fit one tag phase law on a different launch.
            phases=[ref[0][6]]
            for a,b in zip(ref[:120],ref[1:121]):
                phases.append(phases[-1]+math.remainder(b[6]-a[6],math.tau))
            slope=sum((i-60)*y for i,y in enumerate(phases))/sum((i-60)**2 for i in range(121))
            intercept=sum(phases)/121-60*slope
            margins=[sign*u[7]*math.cos(u[6]-intercept-t*slope) for t,u in enumerate(obs) if t>120]
            row['predictive']=dict(slope=slope,intercept=intercept,correct=sum(y>0 for y in margins),
                minimum=min(margins),robust=sum(y>.1 for y in margins),samples=len(margins),
                first_error=next((i+121 for i,y in enumerate(margins) if y<=0),None))
            rows.append(row)
            print(m,v,sign,row['first_error'],row['first_below_margin'],row['windows']['1-720'])
Path('binary.json').write_text(json.dumps(dict(sha256=sha,runs=rows),indent=2)+'\n')
