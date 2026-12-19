from pathlib import Path
from decimal import Decimal as D
from itertools import product
import math,json,sys
times=list(range(16,129,16))
signs=list(product((1,-1,0),(1,-1)))
peak=lambda y:max(map(abs,y))
labels=['free','centered','corrected']
def rows(file,cols):
    out={}
    for line in Path(file).read_text().splitlines():
        val=line.split()
        key=tuple(map(int,val[:cols]))
        assert key not in out
        out[key]=list(map(D,val[cols:]))
        assert all(x.is_finite() for x in out[key])
    return out
def compute_predictions():
    schedule=json.loads(Path('schedule.json').read_text())
    reps={(r['series'],r['role']):r['i'] for r in schedule if r['group']=='anchor' or r['eps']==4e-5}
    vac=rows('fourier.txt',2);jets=rows('forecast.txt',2)
    assert len(vac)==12*8 and len(jets)==68*9
    out=[]
    for r in schedule:
        i=r['i'];j=reps[r['series'],r['role']];k=reps[r['series'],'vacuum']
        dt=D(str(r['eps']))**3
        scale=(D(str(r['eps']))/D(str(schedule[k]['eps'])))**3
        v=dict(i=i,role=r['role'],n=r['n'],series=r['series'],group=r['group'],eps=r['eps'])
        v['central']=[float(jets[j,t][4]) for t in [0]+times]
        v['background_energy']=[float(jets[j,t][3]) for t in [0]+times]
        for h,key in enumerate(labels):
            expected=[float(scale*vac[k,t][h]) for t in times]
            def pred(m):
                return [float(dt*sum(jets[m,t][u]-jets[m,0][u] for u in range(h+1))) for t in times]
            base=pred(k);history=pred(j)
            norm=peak(expected)
            test=peak(x-y for x,y in zip(expected,base))/(norm or 1)
            if norm:assert test<1e-5,(i,h,test)
            v[key]=dict(vacuum=expected,forecast=history,reference=norm,check=test)
        out.append(v)
    return out
def evaluate():
    forecasts=json.loads(Path('predictions.json').read_text())
    raw=rows('raw.txt',4);anchors=rows('anchor.txt',4)
    assert len(raw)==len(forecasts)*54 and len(anchors)==12*54
    anchor_err=max(float(abs(raw[k][j]-v[j])/v[0]) for k,v in anchors.items() for j in range(4))
    for row in forecasts:
        i=row['i']
        def v(s,t):return raw[i,*s,t]
        E0=v((1,1),0)[0];row['initial']=float(E0)
        for j,key in enumerate(labels):
            d=row[key]
            def response(t):
                value=0
                for s in signs:
                    value+=s[1]*(1 if s[0] else -2)*sum(v(s,t)[k]-v(s,0)[k] for k in range(j+1))
                return float(value/4)
            obs=[response(t) for t in times]
            y=d['forecast'];z=d['vacuum'];ref=d['reference']
            err=peak(a-b for a,b in zip(obs,y))
            vac=peak(a-b for a,b in zip(obs,z))
            idx=max(range(len(y)),key=lambda t:abs(y[t]))
            level=1e-11*float(E0)
            d.update(measured=obs,peak=peak(obs),resolved=ref>level,fraction=peak(obs)/float(E0),maxerr=err,
                     score=err/ref if ref else None,legacy=vac/ref if ref else None,
                     gain=vac/err if err else None,sign=obs[idx]*y[idx]>0 if peak(y)>level else None)
            d['pass']=(d['score']<.001 and d['sign'] is not False and (d['legacy']<=.01 or vac>=10*err)) if ref>level else None
    bykey={(r['series'],r['eps'],r['role']):r for r in forecasts}
    comparisons=[]
    for r in forecasts:
        if r['role']!='forward':continue
        points=[bykey[r['series'],r['eps'],role] for role in ('forward','back','reflected','reflectedback')]
        diff=lambda a,b:peak(x-y for x,y in zip(a,b))
        c=dict(series=r['series'],eps=r['eps'],i=r['i'],
            center=diff(points[0]['central'],points[1]['central']),
            isolated=diff(points[0]['background_energy'],points[1]['background_energy'])/points[0]['background_energy'][0])
        for key in labels:
            a,b,u,v=[p[key] for p in points]
            norm=a['reference']
            observed=diff(a['measured'],b['measured'])
            predicted=diff(a['forecast'],b['forecast'])
            symmetry=max(diff(a['measured'],u['measured']),diff(b['measured'],v['measured']))
            error=max(a['maxerr'],b['maxerr'])
            effect=observed>.001*norm and observed>10*max(symmetry,error) and symmetry<.001*norm
            c[key]=dict(response=observed/(norm or 1),predicted=predicted/(norm or 1),
                symmetry=symmetry/(norm or 1),error=error/(norm or 1),effect=effect if norm else None)
        comparisons.append(c)
    return dict(rows=forecasts,comparisons=comparisons,anchor=anchor_err)
if __name__=='__main__':
    if '--predict' in sys.argv:
        pred=compute_predictions()
        print('maximum relative disagreement at zero background',max(r[k]['check'] for r in pred for k in labels))
        Path('predictions.json').write_text(json.dumps(pred,indent=2,allow_nan=False)+'\n')
    else:
        d=evaluate()
        print('anchor',d['anchor'])
        for k in ('free','corrected'):
            for group in ['anchor','new','zero']:
                a=[r[k] for r in d['rows'] if r['group']==group]
                print(k,group,len(a),sum(x['resolved'] for x in a),sum(x['pass'] is True for x in a),
                    max(x['score'] or 0 for x in a),max(x['legacy'] or 0 for x in a))
            for r in d['comparisons']:
                if r['eps']==4e-5:print(k,r['series'],r[k])
        Path('results.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
