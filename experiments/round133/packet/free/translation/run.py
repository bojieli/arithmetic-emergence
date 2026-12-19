from acquire import *
from math import isfinite,log2,fsum
from statistics import median
coeffs={'2':[1.],'4':[4/3,-1/3],'6':[1.5,-.6,.1],'8':[56/35,-28/35,8/35,-1/35]}
def maxabs(x):return max(map(abs,x))
def distance(a,b):return max(abs(x-y) for x,y in zip(a,b))
def span(x):return [min(x),max(x)]
def trial(c,b):
    ident=c['index']*2+b
    p=Path(f'raw{ident}.txt')
    rows=[[float(t) for t in line.split()] for line in p.read_text().splitlines()]
    parent=[[float(t) for t in line.split()] for line in (Path('..')/p).read_text().splitlines()[::4*c['n']]]
    assert len(rows)==len(parent)==c['T']+1 and all(len(u)==64 and u[0]==ident and u[1]==j*4*c['n'] and all(map(isfinite,u)) for j,u in enumerate(rows))
    discrepancy=max(distance(x[:52],y) for x,y in zip(rows,parent))
    x,y,z=zip(*[[a[15]-a[14],a[33]-a[32],a[50]-a[48]-a[49]] for a in rows])
    d={}
    for k,coeff in coeffs.items():
        def at(j):return [fsum(w*a[52+j+3*i] for i,w in enumerate(coeff)) for a in rows]
        probe,source,mean=map(at,[0,1,2])
        ref=maxabs(probe)
        res=[fsum(v) for v in zip(probe,source,mean)]
        d[k]=dict(probe=probe,source=source,ordinary=mean,residual=res,peak=maxabs(res)/ref,terminal=probe[-1],peak_raw=maxabs(res),reference=ref,omitted=max(abs(p+q) for p,q in zip(probe,source))/ref)
    for key,row in d.items():
        row.update(change=row['terminal']/d['2']['terminal']-1,reduction=d['2']['peak']/row['peak'],same_sign=row['terminal']*d['2']['terminal']>0)
    floor=max(distance(x,d['2']['probe']),distance(y,d['2']['source']),distance(z,d['2']['ordinary']))/d['2']['reference']
    return dict(id=ident,index=c['index'],group=c['group'],n=c['n'],beta=c['beta'],law='full' if b else 'blend',data=d,discrepancy=discrepancy,floor=floor)
def summary(rows):
    if not rows:return {}
    out=dict(n=len(rows),common=max(t['discrepancy'] for t in rows),floor=span([t['floor'] for t in rows]))
    for k in coeffs:
        a=[r['data'][k] for r in rows]
        out[k]=dict(peak=span([t['peak'] for t in a]),median=median(t['peak'] for t in a),reduction=span([t['reduction'] for t in a]),max_change=maxabs(t['change'] for t in a),sign=sum(t['same_sign'] for t in a))
    return out
def evaluate(partial):
    verify();rows=[]
    for i in [*range(12),12,13,15,22]:
        for b in (0,1):
            try:rows.append(trial(schedule()[i],b))
            except FileNotFoundError:
                if not partial:raise
    orders=[]
    for r in rows:
        if r['group'] not in ('primary','fine'):continue
        for p in rows:
            if p['group']=='primary' and p['n']*2==r['n'] and p['beta']==r['beta'] and p['law']==r['law']:
                orders.append(dict(n=r['n'],law=r['law'],beta=r['beta'],exponent={k:log2(p['data'][k]['peak']/r['data'][k]['peak']) for k in coeffs}))
    out=dict(rows=rows,orders=orders,all=summary(rows))
    for n in [2,4,8,16]:
        d=[t for t in rows if t['n']==n and t['group'] in ('primary','fine')]
        if d:out[str(n)]=summary(d)
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    d=evaluate(partial)
    for p in d['rows']:
        print(p['id'],p['law'],p['n'],p['beta'],*[f"{x['peak']:.4g}" for x in p['data'].values()],f"{p['floor']:.2g}",p['discrepancy'])
    if not partial:
        assert len(d['rows'])==32
        Path('results.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
