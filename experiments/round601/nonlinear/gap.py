from pathlib import Path
import sys
where=next(Path('../..').glob('round600/*/certify.py'))
sys.path.insert(0,str(where.parent))
exec(where.read_text().split('_,g=graph')[0])
for nw in [1,5]:
    all_levels=levels if nw==1 else sorted([a+b for a in levels for b in [iv(0),p[1],p[2]]],key=lambda q:q.l)
    w=[root(e) for e in all_levels]
    assert all(e.l>=0 for e in w)
    minimum=999*D
    for i,u in enumerate(w):
        for j,v in enumerate(w):
            for sig in (1,-1):
                if i==j==1 and sig==1:continue
                val=u+sig*v-2*w[1]
                assert val.l*val.h>0
                minimum=min(minimum,abs(val.l),abs(val.h))
    print(nw,'gap lower bound',minimum//(D//10**9)/10**9)
