from pathlib import Path
import math,cmath,json,sys
from theory import m
def peak(xs):return max(map(abs,xs))
def analyze(device,partial):
    plans=json.loads(Path('schedule%d.json'%device).read_text())
    r=plans[0]
    ratios=[complex(*v[5:])/complex(*v[3:5]) for v in r['modes'][:3]]
    e0=2/(2+.04*m.f(1)[0]);data=[]
    for design in plans:
        i=design['i']
        f=Path(f'g{device}_{i}.txt')
        if partial and not f.exists():continue
        rows={}
        for z in f.read_text().splitlines():
            vals=z.split();assert len(vals)==19 and int(vals[0])==i
            key=tuple(map(int,vals[1:3]));assert key not in rows
            w=list(map(float,vals[3:]));assert all(map(math.isfinite,w))
            rows[key]=[complex(x,y) for x,y in zip(w[::2],w[1::2])]
        assert len(rows)==12*len(design['periods'])
        for j,level in enumerate(design['levels']):
            def value(t,k):
                if k==4:return rows[j,t][6].real/e0
                z=ratios[k];x,y=rows[j,t][2*k:2*k+2]
                return (y-z.conjugate()*x)/(z-z.conjugate())
            def end(z):return [*z['modal'],z['phase'],z['displacement']]
            ref=end(r['correction'])
            obs=[[] for _ in range(5)];amp=[[] for _ in range(3)]
            for t in design['periods']:
                prod=1.
                for k,w in enumerate(design['theta']):
                    p=value(t,k)/value(0,k)*cmath.exp(1j*t*w)
                    assert abs(p)>0
                    obs[k].append(-cmath.phase(p))
                    amp[k].append(abs(p)-1)
                    prod*=(p/abs(p))**(2 if k==0 else 1)
                obs[3].append(-cmath.phase(prod))
                obs[4].append(value(t,4)-value(0,4))
            for k,v in enumerate(end(design['correction'])):
                den=min(1.,abs(ref[k]*level**2))
                pre=[v*level**2*(t/design['horizon'])**(2 if k==4 else 3) for t in design['periods']]
                delta=[a-b if k==4 else math.remainder(a-b,2*math.pi) for a,b in zip(obs[k],pre)]
                err=peak(delta)/den
                data.append(dict(d=device,n=r['n'],i=i,j=j,k=k,level=level,pred=pre[-1],end=obs[k][-1],obs=obs[k],delta=delta,err=err,scale=den,
                                 unchanged=peak(obs[k])/den,amp=peak(amp[k]) if k<3 else None,passed=err<.02))
    for k in range(5):
        free=[20*peak(x['obs']) for x in data if x['k']==k and x['i']==1]
        threshold=max(free) if free else None
        for i in range(4):
            a=[x for x in data if x['i']==i and x['k']==k]
            if not a:continue
            for x in a:x.update(floor=threshold,scale_resolved=x['scale']>threshold if free else None)
            print(r['n'],i,k,len(a),*[format(v,'.5g') for v in [a[3]['end'],max(x['err'] for x in a),threshold or 0,max(x['amp'] or 0 for x in a)]],
                  sum(bool(x['scale_resolved']) for x in a),[x['j'] for x in a if not x['passed']])
    if not partial:assert len(data)==240
    return data
if __name__=='__main__':
    partial='--partial' in sys.argv
    data=analyze(6,partial)+analyze(7,partial)
    if not partial:Path('results.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
