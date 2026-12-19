from pathlib import Path
from decimal import Decimal
from itertools import product
import math,sys,json
def peak(a):return max(map(abs,a))
def record(r):
    i=r['i']
    data={}
    for z in Path(f'raw{i}.txt').read_text().splitlines():
        v=z.split();assert len(v)==7 and int(v[0])==i
        k=tuple(map(int,v[1:5]));assert k not in data
        data[k]=tuple(map(Decimal,v[5:]))
    assert len(data)==12*len(r['periods'])
    ss=list(product((1,-1,0),(1,-1),(1,-1)))
    E=lambda s,t,h:data[(*s,t)][h]
    E0=E((1,1,1),0,0)
    obs,zero=([float(sum((E(s,t,h)-E(s,0,h))*s[1]*s[2]*(1 if s[0] else -2) for s in ss)/8) for t in r['periods']] for h in (0,1))
    ref=r['reference'];pred=r['correction']['estimate']
    mean=float(sum(E(s,r['horizon'],1) for s in ss if s[0])/8)
    return dict(i=i,source=r['source'],keep=r['keep'],ref=ref,pred=pred/ref,end=obs[-1]/ref,err=abs(obs[-1]-pred)/ref,
        zero=zero[-1]/ref,peakzero=peak(zero)/ref,mean=mean,predmean=r['correction']['uniform'],initial=float(E0),
        observed=obs,zeroobs=zero)
if __name__=='__main__':
    rows=[record(r) for r in json.loads(Path('schedule.json').read_text()) if Path("raw%d.txt"%r['i']).exists()]
    for z in rows:
        print(z['i'],z['source'],z['keep'],*[format(z[k],'.6g') for k in ('pred','end','err','zero','peakzero','mean','predmean')])
    if '--partial' not in sys.argv:
        Path('results.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
