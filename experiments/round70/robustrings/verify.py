"""Compare fixed κ=.25 to previously archived R68 unswitched controls and check budgets."""
from pathlib import Path
from run import load
import json
D=load('samples.txt')
controls={}
for line in Path('baseline.txt').read_text().splitlines():
    row=tuple(map(float,line.split()))
    axis,a,b,m,t=map(int,row[:5])
    assert m==3600 and len(row)==50
    controls[axis,a,b,t]=row
worst=0;matched=0
for (axis,a,b,m),rows in D.items():
    for r in rows:
        assert all(r[j]==0 for j in (36,37,44,46,48))
        if m==1024:
            ctrl=controls[axis,a,b,r[4]]
            for j in range(50):
                if j==3:continue
                err=abs(r[j]-ctrl[j])/max(1,abs(r[j]),abs(ctrl[j]))
                assert err<1e-10,(j,err)
                matched+=1;worst=max(worst,err)
assert matched==7*8*49
initial=[[r[j] for j in range(5,34)] for k,T in D.items() if k[0]==0 and k[3]//10000!=1 for r in T[:1]]
assert all(row==initial[0] for row in initial)
assert len(D)==108
out=dict(cases=len(D),baseline_numbers=matched,max_scaled_difference=worst,equal_launches=len(initial))
Path('verification.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
