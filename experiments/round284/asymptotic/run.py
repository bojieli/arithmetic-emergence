from modes import *
from pathlib import Path
import json
def peak(v):return max(map(abs,v))
def compare():
    forecast={(int(i),int(p)):float(a)+float(b) for i,p,a,b in map(str.split,Path('forecast.txt').read_text().splitlines())}
    values=[]
    for r in json.loads(Path('schedule.json').read_text()):
        i=r['i'];p=[2**j for j in range(18)]
        step=2*m.pi/r['N']
        model=Decomposition(r['n'],r['ids'][0]*step,r['ids'][1]*step,r['gamma'])
        model.prepared=bool(r['dress'])
        coeff=[complex(v[3],v[4]) for v in r['modes'][:3]]
        c=2*coeff[0]**2*coeff[1]*coeff[2]
        actual=[(c*model.predict(t)).real for t in p];expected=[forecast[i,t] for t in p]
        D,terms=effective(model)
        alt=[(c*(D*geom(model.delta,t)-(0. if model.prepared else sum(h*geom(a,t) for _,_,a,h,_ in terms)))).real for t in p]
        algebra=peak(x-y for x,y in zip(actual,alt))
        err=peak(x-y for x,y in zip(actual,expected))
        dif=err/(peak(expected) or 1.)
        print(i,r['group'],r['n'],dif,actual[-1],expected[-1])
        values.append(dict(i=i,n=r['n'],group=r['group'],formula=actual,recurrence=expected,peakerror=dif,forms_error=algebra/(peak(expected) or 1.)))
    return values
def envelope():
    cert=json.loads(Path('verified.json').read_text())
    assert len(cert)==124
    bounds={k:[min(float(z[k][0]) for z in cert),max(float(z[k][1]) for z in cert)] for k in ('beat','scaled','asym','sinc')}
    assert bounds['sinc'][1]<.00003853 and bounds['asym'][1]<7606577.
    curves=[]
    for n in (32,40,48,56,60,62):
        d,b,v,C,T,model=setup(n)
        periods=sorted(set([int(2**(j/128)) for j in range(128,3585)]+[131072,round(math.pi/abs(d))]))
        vals=[v(p) for p in periods]
        app=[1-sinc(d*p) for p in periods]
        assert peak(x-y for x,y in zip(vals,app))<.00003853
        curves.append(dict(n=n,beat=d,periods=periods,ratio=vals,envelope=app,first=round(math.pi/abs(d))))
    return bounds,curves
if __name__=='__main__':
    v=compare()
    print('worst',max(x['peakerror'] for x in v),'algebra',max(x['forms_error'] for x in v))
    bounds,curves=envelope()
    Path('results.json').write_text(json.dumps(dict(bounds=bounds,curves=curves,comparisons=v),indent=2,allow_nan=False)+'\n')
