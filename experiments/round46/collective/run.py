"""Compile dynamical core in a temporary directory, aggregate independent launches."""
import math,cmath,subprocess,tempfile,json,statistics,collections
from pathlib import Path
here=Path(__file__).resolve().parent
def run():
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'core'
        subprocess.run(['c++','-std=c++17','-O3',str(here/'sim.cpp'),'-o',str(exe)],check=True)
        return subprocess.check_output([str(exe)],text=True)
def parse(data):
    groups=collections.defaultdict(list)
    for line in data.splitlines():
        m,l,n,seed,t,k,*v=line.split()
        m,l,n,seed,t,k=map(int,(m,l,n,seed,t,k))
        s,r,mn,mx,norm,overlap,*q=map(float,v)
        amp,base,add,fit=[complex(x,y) for x,y in zip(q[::2],q[1::2])]
        groups[m,n,k,seed].append((s,r,mn,mx,norm,overlap,amp,base,add,fit))
    return groups
def window(rows,t):
    rows=rows[:t]
    s,r,mn,mx,norm,coherence,q,b,a,f=zip(*rows)
    def err(y):
        return math.sqrt(sum(abs(u-v)**2 for u,v in zip(q,y))/sum(abs(x)**2 for x in q))
    def phase(y):
        return sum(cmath.phase(u/v) for u,v in zip(y,(1,)+y[:-1]))
    return dict(actual=phase(q)-phase(b),additive=phase(a)-phase(b),fixed=phase(f)-phase(b),
        err_additive=err(a),err_fixed=err(f),err_null=err(b),terminal_norm=norm[-1],min_coherence=min(coherence),
        min_background=mn[-1],max_background=mx[-1],mean_mass2=s[0])
def aggregate(data):
    groups=parse(data)
    rec=[]
    for m,n,k in sorted(set(i[:3] for i in groups)):
        for t in (6,12,18,24):
            tests=[window(row,t) for key,row in groups.items() if key[:3]==(m,n,k)]
            stats={key:dict(mean=statistics.mean(x[key] for x in tests),
                    sd=statistics.stdev(x[key] for x in tests) if len(tests)>1 else None,
                    lo=min(x[key] for x in tests),hi=max(x[key] for x in tests)) for key in tests[0]}
            rec.append(dict(side=m,volume=5*m**3,count=n,mode=k,t=t,nrep=len(tests),stats=stats))
            if t==24:
                print(m,n,k,*(round(stats[key]['mean'],6) for key in stats),round(stats['actual']['sd'] or 0,6))
    return rec
if __name__=='__main__':
    data=run()
    results=aggregate(data)
    history=[]
    for (m,n,k,seed),series in parse(data).items():
        if len(series)>24:
            history.append(dict(side=m,mode=k,n=n,seed=seed,trajectory=[dict(t=t,**window(series,t)) for t in (24,48,96,144,192)]))
    for row in results:
        st=row['stats']
        assert st['min_background']['lo']>0
        assert st['min_coherence']['lo']>.95
        if row['count']==0:assert st['err_null']['hi']<1e-11
        if row['t']==24 and row['mode']==1 and row['count']==row['volume']//10:
            assert st['err_fixed']['lo']>.06 and st['err_additive']['hi']<.01
    results=dict(aggregates=results,extended=history)
    (here/'results.json').write_text(json.dumps(results,indent=2)+'\n')
