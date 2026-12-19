"""Verify the quartic sign projector's momentum selectivity only."""
from itertools import product
from pathlib import Path
import json
rows=json.loads(Path('../../round267/quartic/schedule.json').read_text())
cases=0
for r in rows:
    m=r['modes'];A,B,C=[x[0]for x in m[:3]]
    N=r['N']
    assert [x[0] for x in m[3:]]==[2*A,A+B,A+C,B+C]
    matches=[s for s in product((-1,1),repeat=4)if sum(i*j for i,j in zip(s,(A,A,B,C)))%N==0]
    assert matches==[(-1,-1,-1,-1),(1,1,1,1)]
    cases+=1
print('quartic alias check passed for',cases,'scheduled launches')
