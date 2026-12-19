"""Recompute analytic Fourier coefficients and exact relabeling controls."""
from pathlib import Path
import math,json,cmath
w=json.load(open('walks.json'));results=json.load(open('results.json'))
peak=0;errors=[]
B=math.tau/5
for curve in w:
    if curve['g']!=0:continue
    e=curve['eta'];coefs=[]
    for b in range(1,5):
        m=[]
        for a in range(5):
            z=sum(cmath.exp(1j*B*r)*p for origin in curve['origins'] for r,p in enumerate(origin['outcomes'][5*a+b]['probs']))/5
            fit=sum((math.comb(b,k)*e**k*(1-e)**(b-k))**2*cmath.exp(1j*B*k*a) for k in range(b+1))
            peak=max(peak,abs(z-fit))
            m.append(z)
        projection=sum(z*cmath.exp(-1j*B*b*a) for a,z in enumerate(m))/5
        peak=max(peak,abs(projection-e**(2*b)))
        coefs.append(projection.real)
    errors.append(dict(eta=e,product_coefficients=coefs))
assert peak<1e-12
data={}
for line in Path('confirm.txt').read_text().splitlines():
    m,h,n,eta,p,x,c,g,d,v,e,t,*r=map(float,line.split())
    if eta not in (1,0) or g or not v or x and eta==1 and not c:continue
    data.setdefault((eta,p,x,e),[]).append(r)
diff=0
for (eta,p,x,e),r in data.items():
    ref=data[eta,p,0,e]
    assert len(ref)==len(r)==241
    for q,z in zip(r,ref):
        diff=max(diff,max(abs(q[k]-z[k]) for k in (0,1,2,3,4,7,9,10,11,12,13)))
assert len(data)==40 and diff<1e-6
summary=dict(formula_max_error=peak,endpoint_relabel_error=diff,coefficients=errors)
Path('checks.json').write_text(json.dumps(summary,indent=2)+'\n')
print(peak,diff)
for name in ('screen','confirm'):
    rows=results[name];lines=['# '+name.title()+' data','', 'Modes 0, 1 and 2 mean arithmetic, folded and constant. G=0 is the ordinary launch and G=1 the magnetic launch. Offset is the start column. The compensation column indicates a residue relabeling at the pure arithmetic endpoint. Gates require both signs.','', '| η | Mode | G | Axis | Offset | Compensation | Median internal fraction | Local / initial | Mobile bit | Distinct clock |','|---:|---:|---:|---|---:|---:|---:|---:|---|---|']
    for a in rows:
        vals=[a['eta'],a['g'],a['p'],'X' if a['axis'] else 'W',a['x'],a['relabel'],f"{a['track']:.5g}",f"{a['mass']:.5g}",a['mobile'],a['clock']]
        lines.append('| '+' | '.join(map(str,vals))+' |')
    Path(name+'.md').write_text('\n'.join(lines)+'\n')
