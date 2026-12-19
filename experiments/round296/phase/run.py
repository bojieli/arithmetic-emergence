from correction import *
import sys
def peak(v):return max(map(abs,v))
def results():
    plans=json.loads(Path('schedule.json').read_text())
    r=json.loads(Path('original.json').read_text())[0]
    ratios=[complex(*v[5:])/complex(*v[3:5]) for v in r['modes'][:3]]
    e0=2/(2+.04*m.f(1)[0]);data=[]
    for design in plans:
        i=design['i']
        f=Path('raw%d.txt'%i)
        if not f.exists():continue
        rows={}
        for z in f.read_text().splitlines():
            vals=z.split();assert len(vals)==19 and int(vals[0])==i
            key=tuple(map(int,vals[1:3]));assert key not in rows
            w=list(map(float,vals[3:]))
            rows[key]=[complex(x,y) for x,y in zip(w[::2],w[1::2])]
        assert len(rows)==12*len(design['periods'])
        for j,level in enumerate(design['levels']):
            def value(t,k):
                if k==4:return rows[j,t][6].real/e0
                z=ratios[k];x,y=rows[j,t][2*k:2*k+2]
                return (y-z.conjugate()*x)/(z-z.conjugate())
            def end(z):return [*z['modal'],z['phase'],z['displacement']]
            ref=end(plans[0]['correction'])
            obs=[[] for _ in range(5)];amp=[[] for _ in range(3)]
            for t in design['periods']:
                for k,w in enumerate(design['theta']):
                    p=value(t,k)/value(0,k)*cmath.exp(1j*t*w)
                    obs[k].append(-cmath.phase(p))
                    amp[k].append(abs(p)-1)
                obs[3].append(2*obs[0][-1]+obs[1][-1]+obs[2][-1])
                obs[4].append(value(t,4)-value(0,4))
            for k,v in enumerate(end(design['correction'])):
                den=abs(ref[k]*level**2)
                pre=[v*level**2*(t/design['horizon'])**(2 if k==4 else 3) for t in design['periods']]
                err=peak(a-b for a,b in zip(obs[k],pre))/den
                data.append(dict(i=i,j=j,k=k,level=level,pred=pre[-1],end=obs[k][-1],obs=obs[k],err=err,scale=den,amp=peak(amp[k]) if k<3 else None,
                                 passed=err<.02 and (pre[-1]==0 or pre[-1]*obs[k][-1]>0)))
    for k in range(5):
        threshold=max([20*peak(x['obs']) for x in data if x['k']==k and x['i']==3] or [0.])
        for i in range(4):
            a=[x for x in data if x['i']==i and x['k']==k]
            if not a:continue
            for x in a:x.update(floor=threshold,resolved=abs(x['pred'])>threshold)
            print(i,k,len(a),*[format(v,'.5g') for v in [a[3]['end'],max(x['err'] for x in a),threshold,max(x['amp'] or 0 for x in a)]],
                  sum(x['resolved'] for x in a),[x['j'] for x in a if not x['passed']])
    if '--partial' not in sys.argv:
        assert len(data)==240
        Path('results.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':results()
