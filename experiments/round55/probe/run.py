from pathlib import Path
import json,math,statistics
from collections import defaultdict
here=Path(__file__).resolve().parent
def read():
    data={}
    for name in ('probe.txt','extra.txt','correct.txt'):
        for line in open(here/name):
            f,a,b,t,r,q,*x=map(float,line.split())
            if name=="correct.txt":t/=5
            force=x[0]+sum(x[7:16]);change=x[17]-x[1]
            d=x[19]/x[18]-x[3]/x[2]
            data[int(f),a,b,t,int(r),int(q)]=dict(momentum=change,initial_charge=x[2],instant=x[0]/.2/x[4],force=change/x[6]/2,charge_displacement=d,core=x[21]/x[20],
            initial_energy=x[6],force_check=abs(change-force)/x[6],charge_check=abs(x[18]/x[2]-1))
    return data
def stats(rows):
    return {k:dict(mean=statistics.mean(x[k] for x in rows),sd=statistics.stdev(x[k] for x in rows),
                   low=min(x[k] for x in rows),high=max(x[k] for x in rows)) for k in ('force','charge_displacement','core')}
def aggregate(data):
    refs={(r['cycles'],s['start'],k['R']):k['flux'] for r in json.load(open(here/'reference.json'))['continuous'] if r['L']==200 for s in r['windows'] for k in s['terms']}
    rows=[]
    for f,a,b in sorted(set(k[:3] for k in data)):
        for start in (120,200):
            for r in (8,16,24,32):
                out=[]
                for q in range(3):
                    samples=[data[f,a,b,t,r,q] for t in range(start,start+40,2)]
                    record=stats(samples)
                    if (f,-a,b,start,r,q) in data:
                        other=[data[f,-a,b,t,r,q] for t in range(start,start+40,2)]
                        record['even_mean']=statistics.mean((u['force']+v['force'])/2 for u,v in zip(samples,other))
                    out.append(record)
                F=[e['force']['mean'] for e in out]
                flux=refs[f,start,r] if b==0 else None
                rows.append(dict(frequency=f,drive=a,bg=b,start=start,distance=r,modes=out,flux=flux))
                if start==200 and (a>0 or not a):
                    print(f,b,r,*('%.4g'%y for y in F), 'spread %.2g'%((max(F)-min(F))/max(map(abs,F))) if max(map(abs,F)) else '', 'sd %.3g'%out[0]['force']['sd'],'dx %.3g'%out[0]['charge_displacement']['mean'],'flux',flux)
    return rows
def stagger(data):
    outputs=[]
    for f in (22,28,40):
        amp=next(a for i,a,b,t,r,q in data if f==i and a>0 and b==0)
        for start in (120,200):
            for r in (8,16,24,32):
                rows=[]
                for q in range(3):
                    probes=[data[f,amp,0.,(5*start+i)/5,r,q] for i in range(200)]
                    record=stats(probes)
                    record['instant_mean']=statistics.mean(u['instant'] for u in probes)
                    rows.append(record)
                outputs.append(dict(f=f,start=start,r=r,modes=rows))
                if start==200:print('staggered',f,r,*('%.7g'%x['force']['mean'] for x in rows), 'immediate X r', *(round(x['instant_mean']*r,5) for x in rows))
    return outputs
def verify(data):
    actual=next(v for (f,a,b,t,r,q),v in data.items() if f==28 and a>0 and b==0 and t==200 and r==16 and q==1)
    rows=[]
    for line in open(here/'finite.txt'):
        e,m,Q,x=map(float,line.split())
        rows.append(dict(eps=e,relative_momentum_error=abs(m/actual['momentum']-1),relative_charge_error=abs(Q/actual['initial_charge']-1),centroid_error=abs(x-actual['charge_displacement'])))
    return rows
if __name__=='__main__':
    data=read();rows=aggregate(data)
    checks={k:max(x[k] for x in data.values()) for k in ('force_check','charge_check')}
    checks['no_drive']=max(abs(x['force']) for k,x in data.items() if k[1]==0)
    checks['sign']=max(abs(x['force']-data[f,-a,b,t,r,q]['force']) for (f,a,b,t,r,q),x in data.items() if b==0 and f==28 and t%2==0)
    print(checks)
    more=stagger(data)
    validation=verify(data)
    assert len(data)==17760 and checks['force_check']<1e-14 and checks['charge_check']<1.e-14 and checks['no_drive']<1.e-14
    assert checks['sign']==0 and validation[4]['relative_momentum_error']<1.e-7
    (here/'results.json').write_text(json.dumps(dict(checks=checks,sets=rows,staggered=more,validation=validation),indent=2)+'\n')
