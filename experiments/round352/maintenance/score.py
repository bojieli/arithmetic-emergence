from pathlib import Path
import json,gzip,math
root=Path(__file__).resolve().parent
def load(path):
    lines=gzip.decompress(path.read_bytes()).decode().splitlines()
    return json.loads(lines[0]),[dict(zip(lines[1].split(),map(float,line.split()))) for line in lines[2:]]
def assess(data):
    c=min(r['core'] for r in data)
    o=min(r['overlap'] for r in data)
    d=max(r['distance'] for r in data)
    return dict(coremin=c,overlapmin=o,dmax=d,dmin=min(r['distance'] for r in data),passes=c>=.9 and o>=.9 and d<=.1)
def score(args,rows):
    arm,period,n,h,dt,R,T=args[:7]
    assert len([r for r in rows if not r['code']])==T//4+1
    e0=rows[0]['energy']
    events=[]
    err=drift=work=delta=0.
    for i,r in enumerate(rows):
        if r['code']:
            pre=rows[i-1]
            assert pre['t']==r['t'] and not pre['code']
            event={k:r[k]-pre[k] for k in ['action','energy','kinetic','scalar_velocity','interaction']}
            if arm==3 and r['code']==2:
                assert abs(event['energy']-.001)<1e-12
            else:assert abs(event['scalar_velocity'])<1e-12
            work+=event['energy']
            delta+=event['action']
            events.append(dict(t=r['t'],code=r['code'],**event))
        err=max(err,abs(r['energy']+r['flux']-e0-work))
        drift=max(drift,abs(r['action']-1-delta))
        assert r['distance']+1e-10>=abs(1-r['action']) and r['action']+1e-10>=r['overlap']
    def span(a,b):return assess([r for r in rows if not r['code'] and a<=r['t']<=b])
    cycles=[span(j*period-20,j*period) for j in range(1,n+1)]
    def total(code):
        return {k:sum(r[k] for r in events if r['code']==code) for k in ['action','energy','kinetic','interaction','scalar_velocity']}
    return dict(args=args,attack=total(1),support=total(2),events=events,cycles=cycles,passed=sum(c['passes'] for c in cycles),
                tail=span(T-200,T),final=rows[-1],energy_residual=err,action_residual=drift)
out={}
curves={}
for path in sorted(root.glob('*.gz')):
    args,rows=load(path)
    out[path.stem]=r=score(args,rows)
    curves[path.stem]=rows
    print(path.stem, ''.join('+' if a['passes'] else '-' for a in r['cycles']),
          *['%.5f'%x for x in [r['final']['action'],r['tail']['coremin'],r['tail']['overlapmin'],r['tail']['dmax'],r['support']['action'],r['attack']['energy'],r['support']['energy'],r['support']['kinetic']]], '%.3g'%r['action_residual'],'%.3g'%r['energy_residual'])
for k,r in out.items():
    if k.startswith(('coarse','dt','box')):
        base=curves['default'+k[-1]]
        assert len(base)==len(curves[k])
        r['change']={name:max(abs(a[name]-b[name]) for a,b in zip(base,curves[k])) for name in ('core','distance','overlap','action')}
for key,r in out.items():
    if key.startswith(('rough','half','wide')):
        base=curves['strong'+key[-1]]
        r['change']={name:max(abs(a[name]-b[name]) for a,b in zip(base,curves[key])) for name in ('core','distance','overlap','action')}
    if len(r['args'])==8:
        rows=curves[key]
        r['before_support']=[assess([z]) for z in rows if z['t'] in (16,116,216,316) and not z['code']]
        r['after_support']=[assess([z]) for z in rows if z['code']==2]
assert len(out)==26 and max(r['action_residual'] for r in out.values())<1e-10
(root/'results.json').write_text(json.dumps(out,indent=2)+'\n')
