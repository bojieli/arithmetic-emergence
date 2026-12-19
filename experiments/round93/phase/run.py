from math import atan,atan2,remainder,tau,fsum,hypot
from pathlib import Path
from statistics import median
import json
def slope(vals):
    t=[1.6*(j-.5*(len(vals)-1)) for j in range(len(vals))]
    return fsum(a*b for a,b in zip(t,vals))/fsum(a*a for a in t)
z=json.loads(Path('observations.json').read_text())
results=[]
for row in z['data']:
    c=row['c'];s=c['width'];a=c['amp']
    D,E=c['curvature']
    prev=theta=x=0.
    angles=[];adjusted=[];amplitudes=[]
    for j,(position,u,v) in enumerate(row['raw']):
        t=j*1.6
        x+=remainder(position-prev,.2*c['n']);prev=position
        w=-atan2(v,u)+c['q']*x/.2-c['frequency']*t
        theta+=remainder(w-theta,tau)
        angles.append(theta)
        adjusted.append(theta-atan(D*t/s**2)-.5*atan(E*t/s**2))
        amplitudes.append(hypot(u,v))
    assert len(angles)==1+c['steps']//8
    mid=len(angles)//2
    observed=slope(adjusted)
    cubic=a*a*z['g']
    plane=cubic*z['shifts'].get(str(a),1.)
    y=dict(n=row['n'],i=row['i'],a=a,s=s,linear_residual=slope(angles),
        residual=observed,first=slope(adjusted[:mid+1]),second=slope(adjusted[mid:]),
        maximum=max(abs(u-v) for u,v in zip(angles,angles[1:])),
        min_amplitude=min(amplitudes)/amplitudes[0],cubic=cubic,plane=plane if str(a) in z['shifts'] else None,
        cubic_miss=abs(observed-cubic),plane_miss=abs(observed-plane) if str(a) in z['shifts'] else None)
    print(y['n'],y['i'],a,*['%.6g'%y[t] for t in ['linear_residual','residual','first','second','cubic_miss']],y['plane_miss'])
    results.append(y)
for n in [87,88,90]:
    a=[v for v in results if v['n']==n and v['a']>=25]
    if not a:continue
    for key in ['cubic_miss','plane_miss']:
        print(n,key,len(a),sum(v[key]<.001 for v in a),median(v[key] for v in a))
Path('results.json').write_text(json.dumps(results,indent=1)+'\n')
