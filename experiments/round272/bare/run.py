from pathlib import Path
from decimal import Decimal
from itertools import product
import math,cmath,sys,json
def peak(a):return max(map(abs,a))
def calculate(partial=False):
    forecast={(int(i),int(p)):float(a)+float(b) for i,p,a,b in map(str.split,Path('forecast.txt').read_text().splitlines())}
    entries={}
    for row in Path('raw.txt').read_text().splitlines():
        v=row.split()
        if partial and len(v)!=7:continue
        assert len(v)==7
        idx=tuple(map(int,v[:5]))
        assert idx not in entries
        entries[idx]=tuple(map(Decimal,v[5:]))
    inputs=json.loads(Path('schedule.json').read_text())
    if not partial:assert len(entries)==len(inputs)*12*19
    out=[]
    for r in inputs:
        i=r['i']
        if partial and (i,0,-1,-1,131072) not in entries:continue
        ss=list(product((1,-1,0),(1,-1),(1,-1)))
        E=lambda s,t:entries[(i,*s,t)][0]
        E0=E((1,1,1),0)
        times=[1<<j for j in range(18)]
        delta=r['delta'];C=complex(*r['coeff'])
        pred=[forecast[i,p] for p in times]
        obs=[float(sum((E(s,t)-E(s,0))*s[1]*s[2]*(1 if s[0] else -2) for s in ss)/8) for t in times]
        relative=peak(pred)/float(E0)
        error=peak(x-y for x,y in zip(obs,pred))/peak(pred) if peak(pred) else None
        j=max(range(len(times)),key=lambda j:abs(pred[j]))
        raw=max(float(abs(E(s,t)/E(s,0)-1)) for s in ss for t in times)
        z=dict(i=i,group=r['group'],n=r['n'],level=r['A'],initial=float(E0),
               relative=relative,expected=pred,obs=obs,error=error,sign=pred[j]*obs[j]>0,raw=raw,
               uniform=max(float(entries[(i,*s,t)][1]/E0) for s in ss for t in times),
               doubling=peak(obs)/peak(out[-1]['obs']) if r['group']=='primary' and r['A']==2e-6 else None)
        out.append(z)
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    rows=calculate(partial)
    for r in rows:
        print(r['i'],r['group'],r['n'],r['sign'],*[format(v or 0,'.5g') for v in [r['relative'],r['error'],r['raw'],r['uniform'],r['doubling']]])
    if not partial:Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
