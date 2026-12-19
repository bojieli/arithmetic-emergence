from pathlib import Path
import math as m, json,bisect,itertools,statistics
def read(path):
    a=[[]for _ in range(9)]
    for line in path.read_text().splitlines():
        i,n,x,q,j,p,z,c=map(float,line.split());a[int(i)].append((x,q,j,p,z))
    return a,c
def phase(r):
    return [0]+list(itertools.accumulate(m.remainder(x[3]-y[3],m.tau)for x,y in zip(r,r[1:])))
def at(t,p,x):
    if not t[0]-1e-8<=x<=t[-1]+1e-8:return None
    j=max(1,min(len(t)-1,bisect.bisect_left(t,x)))
    return p[j-1]+(x-t[j-1])/(t[j]-t[j-1])*(p[j]-p[j-1])
def integrate(y):return [0]+list(itertools.accumulate(.1*x for x in y))
def vmax(z):return max(map(abs,z))
def rms(z):return m.sqrt(sum(x*x for x in z)/len(z))
def difference(x,y):return [u-v for u,v in zip(x,y)]
grid=[.1*j for j in range(321)]
def measure(path):
    records,c=read(path)
    phases=[phase(r)for r in records]
    ref=phases[0]
    valid=all(x<y for x,y in zip(ref,ref[1:]))
    out=[];history=[]
    for i,(r,p) in enumerate(zip(records,phases)):
        k=.05*(i if i<5 else 4-i)
        v=[10*(y[0]-x[0])/c for x,y in zip(r,r[1:])]
        if vmax(v[:300])>=1:
            out.append(dict(k=k,maxSpeed=vmax(v[:300])))
            history.append(None);continue
        tau=integrate([m.sqrt(1-b*b) if abs(b)<1 else 0 for b in v])
        slow=integrate([1-.5*b*b for b in v])
        age=[at(ref,grid,x)for x in p[:301]] if valid else []
        z=dict(k=k,tau=tau[300],slow=slow[300],nullError=(30-tau[300])/tau[300],vmax=vmax(v[:300]),
           minStep=min(y-x for x,y in zip(p[:300],p[1:])),maxStep=max(y-x for x,y in zip(p[:300],p[1:])),
           minMoment=min(t[2]for t in r[:301]),minContrast=min(t[4]for t in r[:301])/max(t[4]for t in r[:301]),
           angle=p[300],phaseLag=ref[300]-p[300],predictedLag=ref[300]-at(grid,ref,tau[300]),
           phaseDifference=vmax(difference(p[:301],ref)),maxSeparation=(slow[300]-tau[300])/tau[300])
        if valid and None not in age:
            z.update(age=age[-1],observedDelay=30-age[-1],predictedDelay=30-tau[300],delayShare=(30-age[-1])/(30-tau[300])if i else None,
                  ageError=vmax(difference(age,tau))/tau[300],bias=age[-1]-tau[300],
                  noSlowError=vmax(difference(age,grid))/30,quadraticError=vmax(difference(age,slow))/slow[300],
                  totalAngleRule=30*p[300]/ref[300])
        d={}
        for key,s in [('exact',tau),('weak',slow),('none',grid)]:
            err=[x-at(grid,ref,t)for x,t in zip(p[:301],s)]
            d[key]=dict(max=vmax(err),rms=rms(err),at30=err[-1],peakTime=.1*max(range(301),key=lambda j:abs(err[j])))
        z['radians']=d
        out.append(z)
        history.append(dict(exact=tau,weak=slow,none=grid,phase=p,path=[z[0]for z in r]))
    metrics={}
    modes=['exact','weak','none']
    if all('age'in z for z in out[:5]):
        factor=out[2]['delayShare']
        for h in history[:5]:h['scaled']=[t-factor*(t-v)for t,v in zip(grid,h['exact'])]
        modes.append('scaled')
    for key in modes:
        curves=[[at(t[key][:301],t['phase'][:301],i*.1)for i in range(291)]for t in history[:5]if t]
        err=[x-y for a,b in itertools.combinations(curves,2)for x,y in zip(a,b)if x!=None and y!=None]
        held=[x-y for a,b in itertools.combinations([v for i,v in enumerate(curves) if i not in (0,2)],2)for x,y in zip(a,b)if x!=None and y!=None]
        metrics[key]=dict(rms=rms(err),peak=vmax(err),n=len(err),heldrms=rms(held),heldpeak=vmax(held))
    if all('age'in z for z in out[:5]):
        d=out[2]['delayShare']
        for z in out[1:5]:z['frozenAgeError']=(z['observedDelay']-d*z['predictedDelay'])/z['tau']
    parity=[vmax(difference(phases[i],phases[i+4]))for i in range(1,5)]
    return dict(rows=out,pairs=metrics,parity=parity,restMonotone=valid),history
data={};raw={}
for path in sorted(Path('.').glob('*.tsv')):
    a,h=measure(path);data[path.stem]=a;raw[path.stem]=h
    print(path.stem,[(round(z.get('ageError',99),6),round(z.get('delayShare',99),4))for z in a['rows'][1:5]],'rms',*(round(z['rms'],5)for z in a['pairs'].values()))
assert len(data)==12
for base,x in zip(json.loads(Path('centroid.json').read_text()),data['source']['rows']):
    assert abs(base['age']-x['tau'])<1e-10 and abs(base['endpoint_error']-x['bias'])<1e-10
for k,a in data.items():
    a['compare']=[]
    for r,s in zip(raw['source'][:5],raw[k][:5]):
        if not s:continue
        a['compare'].append(dict(angle=vmax(difference(r['phase'][:301],s['phase'])),path=vmax(difference(r['path'][:301],s['path'])),tau=vmax(difference(r['exact'][:301],s['exact']))))
json.dump(data,open('results.json','w'),indent=1)
for z in data['source']['rows'][1:5]:print(z)
