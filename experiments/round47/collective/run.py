"""Compile dynamical core in a temporary directory, aggregate independent launches."""
import math,cmath,subprocess,tempfile,json,statistics,collections
from pathlib import Path
here=Path(__file__).resolve().parent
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
def read():
    groups=collections.defaultdict(list)
    for filename in ('gpu.txt','follow.txt','groups.txt','kick.txt'):
        for line in (here/filename).read_text().splitlines():
            size,count,seed,t,*fields=line.split()
            size,count,seed,t=map(int,(size,count,seed,t))
            s,*data=map(float,fields)
            if t==1:
                b=bp=.5
                vals=[]
                for k in (0,1.0335520108566278,4.):
                    pre=cmath.exp(-2j*math.asin(.1*math.sqrt(.8-.1*math.log(.25)+k)))
                    vals.append([[1.,pre] for _ in range(3)])
            r=.8-.1*math.log(b*b)
            for j,k in enumerate((0,1.0335520108566278,4.)):
                x,y,power=data[3*j:3*j+3]
                q=complex(x,y)
                for z,c in zip(vals[j],(r+k,s+k,s*(r+k)/r)):
                    z[0],z[1]=(2-.04*c)*z[0]-z[1],z[0]
                out=groups[size,count,j,seed]
                if len(out)>=t:
                    assert (s,q,math.sqrt(power))==(out[t-1][0],out[t-1][6],out[t-1][4])
                    continue
                assert len(out)+1==t and power>0 and all(map(math.isfinite,(s,x,y,power)))
                out.append((s,r,0.,0.,math.sqrt(power),abs(q)**2/power,q,*(z[0] for z in vals[j])))
            b,bp=2*b-bp+.04*(-b+.1*b*math.log(b*b)),b
    return groups
def benchmark(gpu):
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'core'
        subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off',str(here/'cpu.cpp'),'-o',str(exe)],check=True)
        cpu=parse(subprocess.check_output([str(exe)],text=True))
    checks=[]
    for t in (24,96):
        gap=lambda i:max(abs(a[i]-b[i]) for key,series in cpu.items() for a,b in zip(series[:t],gpu[key][:t]))
        checks.append(dict(t=t,mass_error=gap(0),projection_error=gap(6),overlap_error=gap(5)))
    return checks
def aggregate(groups):
    rows=[]
    for m,n,k in sorted(set(i[:3] for i in groups)):
        for t in (12,24,48,96,128,256,512):
            tests=[window(row,t) for key,row in groups.items() if key[:3]==(m,n,k) and len(row)>=t]
            if not tests:continue
            stats={key:dict(mean=statistics.mean(x[key] for x in tests),
                    sd=statistics.stdev(x[key] for x in tests) if len(tests)>1 else None,
                    lo=min(x[key] for x in tests),hi=max(x[key] for x in tests)) for key in tests[0] if 'background' not in key}
            rows.append(dict(side=m,volume=5*m**3,count=n,mode=k,t=t,nrep=len(tests),stats=stats))
            if k==1 and t in (24,96,512):print(m,n,t,*(round(stats[key]['mean'],7) for key in stats),round(stats['actual']['sd'] or 0,7))
    return rows
if __name__=='__main__':
    groups=read()
    data=[]
    for j,name in enumerate(('sites_modulo','sites','fibers','blocks','kick_sites','kick_fibers','kick_blocks')):
        part=aggregate({k:v for k,v in groups.items() if k[3]//100==j})
        for row in part:row['pattern']=name
        data.extend(part)
    checks=benchmark(groups)
    print(checks)
    assert max(q['projection_error'] for q in checks)<1e-9
    assert sum(map(len,groups.values()))==3*(2688+3488+2*1152-288)
    for row in data:
        if not row['pattern'].startswith('kick') and row['mode']==1 and row['count']==row['volume']//10 and row['t']==24:
            assert row['stats']['err_additive']['hi']<.015
            assert row['stats']['err_fixed']['lo']>.04
    (here/'results.json').write_text(json.dumps(dict(checks=checks,aggregates=data),indent=2)+'\n')
