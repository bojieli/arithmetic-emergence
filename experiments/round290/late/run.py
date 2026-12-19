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
    E=lambda s,t:data[(*s,t)][0]
    E0=E((1,1,1),0)
    obs=[float(sum((E(s,t)-E(s,0))*s[1]*s[2]*(1 if s[0] else -2) for s in ss)/8) for t in r['periods']]
    pred=r['forecast']
    error=peak(x-y for x,y in zip(obs,pred))
    early=r['periods'].index(131072)
    z=dict(i=i,group=r['group'],A=r['A'],initial=float(E0),observed=obs,periods=r['periods'],
           forecast=pred,prepared=r['prepared'],error=error/peak(pred) if peak(pred) else None,
           relative=peak(pred)/float(E0),measured=peak(obs)/float(E0),
           raw=max(float(abs(E(s,t)/E(s,0)-1)) for s in ss for t in r['periods']),
           zero=max(float(data[(*s,t)][1]/E0) for s in ss for t in r['periods']),
           early=obs[early]/r['prepared'][early] if r['prepared'][early] else None,
           late=obs[-1]/r['prepared'][-1] if r['prepared'][-1] else None)
    return z
def run():
    rows=[record(r) for r in json.loads(Path('schedule.json').read_text()) if Path("raw%d.txt"%r['i']).exists()]
    if not rows:return {}
    for r in rows:
        r['vs_primary']=r['observed'][-1]/rows[0]['forecast'][-1]
        print(r['group'],*[format(v or 0,'.6g') for v in (r['error'],r['relative'],r['measured'],r['raw'],r['zero'],r['early'],r['late'],r['vs_primary'])])
    return dict(rows=rows,doubling=rows[1]['observed'][-1]/rows[0]['observed'][-1] if len(rows)>1 else None)
if __name__=='__main__':
    z=run()
    print('doubling',z.get('doubling'))
    if '--partial' not in sys.argv:Path('results.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
