import json,math,sys
from decimal import Decimal as D
from pathlib import Path
from itertools import product
def peak(xs):return max(map(abs,xs))
def evaluate(partial=False):
    rows=json.loads(Path('schedule.json').read_text())
    pred={(int(v[0]),int(v[1])):list(map(float,v[2:])) for v in map(str.split,Path('predictions.txt').read_text().splitlines())}
    data={}
    for t in Path('raw.txt').read_text().splitlines():
        v=t.split()
        if partial and len(v)!=8:continue
        assert len(v)==8
        k=tuple(map(int,v[:4]))
        assert k not in data
        data[k]=list(map(D,v[4:]))
    if not partial:assert len(data)==len(rows)*54
    times=range(16,129,16)
    signs=list(product([1,-1,0],[1,-1]))
    out=[]
    for r in rows:
        i=r['i']
        if partial and (i,0,-1,128) not in data:continue
        Y=lambda a,b,t:data[i,a,b,t]
        e0=Y(1,1,0)[0]
        z=dict(index=i,group=r['group'],n=r['n'],s=r['s'],bg=r['bg'],eps=r['eps'],initial=float(e0))
        z['zero']=float(max(Y(a,b,t)[3]/e0 for a,b in signs for t in [0,*times]))
        for j,name in enumerate(['free','centered','corrected']):
            def exc(a,b,t):
                return sum(Y(a,b,t)[k]-Y(a,b,0)[k] for k in range(j+1))
            pairs=[float(sum(exc(a,b,t)*b*(1 if a else -2) for a,b in signs)/4) for t in times]
            predictions=[pred[i,t][j] for t in times]
            ref=peak(pred[2,t][j] for t in times)
            diff=peak(x-y for x,y in zip(pairs,predictions))
            imax=max(range(len(pairs)),key=lambda k:abs(predictions[k]))
            z[name]=dict(signal=peak(pairs),expected=peak(predictions),paired=pairs,predicted=predictions,
               relative=peak(pairs)/float(e0),raw=float(max(abs(exc(a,b,t))/Y(a,b,0)[0] for a,b in signs for t in times)),
               maxerr=diff,relerr=diff/peak(predictions) if peak(predictions) else None,
               score=diff/max(peak(predictions),ref) if r['group']!='primary' else diff/peak(predictions),
               sign=predictions[imax]*pairs[imax]>0,peak_period=(1+imax)*16)
            if r['group']=='primary' and r['eps']==2e-5:z[name]['doubling']=peak(pairs)/out[-1][name]['signal']
        z['ratio']=z['corrected']['signal']/z['free']['signal'] if z['free']['signal'] else None
        out.append(z)
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    out=evaluate(partial)
    for r in out:
        print(r['index'],r['group'],r['s'],r['bg'],*[format(v or 0,'.4g') for v in (r['free']['score'],r['corrected']['score'],
              r['free']['relative'],r['corrected']['relative'],r['ratio'],r['free']['raw'],r['corrected']['raw'],r['corrected'].get('doubling'))])
    if not partial:Path('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
