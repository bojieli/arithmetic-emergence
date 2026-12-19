from pathlib import Path
import math,cmath,json
import model as m
m.dim=3
def peak(xs):return max(map(abs,xs))
def analyze(device,i):
    u=json.loads(Path('schedule.json').read_text())[i]
    r=json.loads(Path('original.json').read_text())[0]
    ratios=[complex(*v[5:])/complex(*v[3:5]) for v in r['modes'][:3]]
    e0=2/(2+.04*m.f(1)[0]);data=[]
    def read(filename):
        rows={}
        for z in Path(filename).read_text().splitlines():
            vals=z.split();assert len(vals)==19 and int(vals[0])==i
            key=tuple(map(int,vals[1:3]));assert key not in rows
            w=list(map(float,vals[3:]));assert all(map(math.isfinite,w))
            rows[key]=[complex(x,y) for x,y in zip(w[::2],w[1::2])]
        return rows
    rows=read(f'g{device}.txt')
    earlier=read(f'ref{i}.txt')
    P=u['horizon'];L=4*P
    times=sorted({0,*[1<<k for k in range(L.bit_length())],*[j*L//32 for j in range(1,33)]})
    assert len(rows)==12*len(times)
    overlap=rows.keys()&earlier.keys()
    print(device,len(overlap),'maximum overlap difference',max(abs(a-b) for j in overlap for a,b in zip(rows[j],earlier[j])))
    for j,level in enumerate(u['levels']):
        def value(t,k):
            if k==4:return rows[j,t][6].real/e0
            z=ratios[k];x,y=rows[j,t][2*k:2*k+2]
            return (y-z.conjugate()*x)/(z-z.conjugate())
        obs=[[] for _ in range(5)];amp=[[] for _ in range(3)]
        for t in times:
            prod=1.
            for k,w in enumerate(u['theta']):
                p=value(t,k)/value(0,k)*cmath.exp(1j*t*w)
                assert abs(p)>0
                obs[k].append(-cmath.phase(p))
                amp[k].append(abs(p)-1)
                prod*=(p/abs(p))**(2 if k==0 else 1)
            obs[3].append(-cmath.phase(prod))
            obs[4].append(value(t,4)-value(0,4))
        c=u['correction']
        for k,v in enumerate([*c['modal'],c['phase'],c['displacement']]):
            pre=[v*level**2*(t/P)**(2 if k==4 else 3) for t in times]
            delta=[a-b if k==4 else math.remainder(a-b,2*math.pi) for a,b in zip(obs[k],pre)]
            h=times.index(P)
            err=peak(delta)/min(1.,abs(pre[-1]))
            one=abs(delta[h])/min(1.,abs(pre[h]))
            four=abs(delta[-1])/min(1.,abs(pre[-1]))
            data.append(dict(d=device,i=i,j=j,k=k,level=level,pred=pre,obs=obs,periods=times,delta=delta,err=err,
                             one=one,four=four,amp=peak(amp[k]) if k<3 else None,passed=err<.02))
    for k in range(5):
        a=[x for x in data if x['k']==k]
        print(device,k,*[format(v,'.7g') for v in [max(x['one'] for x in a),max(x['four'] for x in a),max(x['err'] for x in a),max(x['amp'] or 0 for x in a),max(peak(x['delta']) for x in a)]],
              [x['j'] for x in a if not x['passed']])
    return data
if __name__=='__main__':
    data=analyze(6,0)+analyze(7,2)
    assert len(data)==120
    Path('results.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
