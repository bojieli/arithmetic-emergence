from pathlib import Path
import json
from decimal import Decimal
from itertools import product
from correction import test
def run():
    designs=json.loads(Path('schedule.json').read_text())
    estimates=json.loads(Path('estimate.json').read_text())
    data={}
    for line in Path('endpoints.txt').read_text().splitlines():
        f=line.split()
        key=tuple(map(int,f[:5]))
        assert key not in data
        data[key]=tuple(map(Decimal,f[5:]))
    assert len(data)==24*len(designs)
    ss=list(product((1,-1,0),(1,-1),(1,-1)))
    results=[]
    for r,pre in zip(designs,estimates):
        i=r['i'];t=r['horizon']
        assert i==pre['i']
        ref=estimates[0]['old']*(r['A']/designs[0]['A'])**4
        E=lambda s,t,h:data[(i,*s,t)][h]
        obs,zero=(float(sum((E(s,t,h)-E(s,0,h))*s[1]*s[2]*(1 if s[0] else -2) for s in ss)/8) for h in (0,1))
        mean=float(sum(E(s,t,1) for s in ss if s[0])/8)
        formula=test(r,1)
        assert abs(formula['estimate']-pre['estimate'])<=1e-10*ref
        pm=formula['uniform']
        z=dict(group=r['group'],**pre,ref=ref,obs=obs,zero=zero,mean=mean,predmean=pm,
               mean_relative=mean/pm-1 if pm else None,initial=float(E((1,1,1),0,0)),
               before=(obs-pre['old'])/ref,after=(obs-pre['estimate'])/ref,
               direct=zero/ref,after_subtraction=(obs-zero-pre['estimate'])/ref)
        results.append(z)
        print(r['group'],*[format(z[k] or 0,'.7g') for k in ['obs','before','after','direct','mean','mean_relative','after_subtraction']])
    Path('results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':run()
