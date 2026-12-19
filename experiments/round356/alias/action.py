from prepare import *
from pathlib import Path
from statistics import mean
def work(d,row):
    r=Rule(N,q,tuple(d['low']),d['on'])
    x={k:complex(a,b) for k,a,b,_,_ in row}
    E=Eref*d['scale']**2
    out=dict(q=0.,lower=0.,upper=0.,flux=0.,angle=0.)
    records=[]
    for k in r.low:
        t1,_,A=r.eig(k);t2,_,B=r.eig(k+q);tq,_,C=r.eig(q)
        omega=t1+t2+tq
        profile=sum(a*b*c for a,b,c in zip(A,B,C))
        product=x[k].conjugate()*x[k+q]*x[q].conjugate()
        I=.5*n*n*d['gamma']*r.kernel(-k,k+q)*(product*profile*geom(omega,P)).imag/E
        out['q']+=tq*I;out['lower']+=t1*I;out['upper']+=t2*I;out['flux']+=I
        out['angle']+=(omega-math.tau)*I
        records.append(dict(k=k,mismatch=P*(omega-math.tau),profile=[profile.real,profile.imag],action=I))
    out['total']=out['lower']+out['upper']+out['q']
    out['folded']=out['total']-math.tau*out['flux']
    out['records']=records
    return out
def analyze():
    v=json.load(open('plan.json'));f=json.load(open('forecast.json'))
    tests=[]
    for d in v:
        for group in range(4):
            z=work(d,d['rows'][3*group])
            a=next(r for r in f if r['case']==d['case'] and r['batch']==d['batch'] and r['group']==group)
            err=max(abs(z[k]-a[k]) for k in ('lower','upper','q'))
            tests.append(dict(case=d['case'],batch=d['batch'],group=group,**z,error=err))
    print('absolute difference',max(x['error'] for x in tests))
    for k in range(4):
        z=next(x for x in tests if x['case']==k)
        print(k,z['q'],z['total'],z['folded'],[round(y['mismatch'],3) for y in z['records']])
    json.dump(tests,open('action.json','w'),indent=1)
    if Path('results.json').exists():
        d=json.load(open('results.json'))['summary']
        for name,low,on,*_ in cases:
            x=d[name]['odd'];r=Rule(N,q,low,on)
            print(name,'normalized one-cycle residual',(x['free']-math.tau/r.theta(q)*x['q'])/d['driven']['odd']['free'])
if __name__=='__main__':analyze()
