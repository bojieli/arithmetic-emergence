"""Blinded time reconstruction from causal covers and traveling fields."""
import random,math,statistics,json,bisect
from pathlib import Path
rng=random.Random(370919)
tau=math.tau
def wrap(z):
    return math.remainder(z,tau)

def decode(parents,signals,anchors):
    # No event times, coordinates, grid dimensions or sampler law provided.
    root=next(k for k,p in enumerate(parents) if not p)
    sink=next(iter(set(range(len(parents)))-{p for ps in parents for p in ps}))
    cache={root:(0.,0.)}
    def phase(i):
        if i not in cache:
            cache[i]=tuple(sum(phase(p)[d]+wrap(signals[i][d]-signals[p][d])
                           for p in parents[i])/len(parents[i]) for d in (0,1))
        return cache[i]
    spans=phase(sink)
    fractions=[tuple(phase(i)[d]/spans[d] for d in (0,1)) for i in range(len(signals))]
    def level(y,d):
        # Independent reference is known to turn between 1/2 and 1 cycle,
        # readings are phases on an arc with margins of at least 0.1 cycle.
        return (y[d]-anchors[root][d])/(anchors[sink][d]-anchors[root][d])
    maps=[]
    for d in (0,1):
        pairs=sorted((fractions[i][d],level(y,d)) for i,y in anchors.items())
        maps.append(tuple(zip(*pairs)))
    def interpolate(z,d):
        x,y=maps[d]
        k=min(max(1,bisect.bisect(x,z)),len(x)-1)
        return y[k-1]+(z-x[k-1])*(y[k]-y[k-1])/(x[k]-x[k-1])
    warped=[tuple(interpolate(z[d],d) for d in (0,1)) for z in fractions]
    def predictions(arr):
        return [(sum(z)/2,tuple(anchors[root][d]+z[d]*(anchors[sink][d]-anchors[root][d]) for d in (0,1))) for z in arr]
    return predictions(fractions),predictions(warped),spans

def trial(n,sigma,shared,irregular=False):
    # Null grid with uneven spacings. Permute records to blind the solver.
    axes=[[0.]+[(j+rng.uniform(-.31,.31))/n for j in range(1,n)]+[1.] for _ in range(2)]
    if irregular:
        axes=[[z-.5*math.sin(tau*z)/tau for z in axis] for axis in axes]
    labels=[(i,j) for i in range(n+1) for j in range(n+1)]
    rng.shuffle(labels)
    lookup={z:i for i,z in enumerate(labels)}
    parents=[[lookup[p] for p in ((i-1,j),(i,j-1)) if p in lookup] for i,j in labels]
    shifts=[rng.uniform(-math.pi,math.pi) for _ in range(2)]
    def warp(x):
        return x+.58*math.sin(tau*x)/tau
    points=[(axes[0][i],axes[1][j]) for i,j in labels]
    alt=[tuple(map(warp,z)) for z in points]
    assert all(all(alt[p][d]<=alt[i][d] for d in (0,1)) for i,ps in enumerate(parents) for p in ps)
    signals=[tuple(wrap(3*tau*z[d]+shifts[d]+rng.gauss(0,sigma)) for d in (0,1)) for z in alt]
    refs=[tuple(wrap(.7*tau*(q-.5)+rng.gauss(0,sigma)) for q in z) for z in (alt if shared else points)]
    # Anchor events share no null-coordinate level with any scored event.
    training=list(range(0,n+1,n//6))
    other=training[1:-1]
    rng.shuffle(other)
    anchors={lookup[p]:refs[lookup[p]] for p in zip(training,[0]+other+[n])}
    held=[k for k,(i,j) in enumerate(labels) if i not in training and j not in training]
    base,fit,spans=decode(parents,signals,anchors)
    def test(pred):
        M=len(held)
        return [math.sqrt(sum((pred[i][0]-sum(points[i])/2)**2 for i in held)/M),
                math.sqrt(sum(wrap(pred[i][1][d]-refs[i][d])**2 for d in (0,1) for i in held)/(2*M))]
    heights={root:0 for root,p in enumerate(parents) if not p}
    def height(i):
        if i not in heights:heights[i]=max(map(height,parents[i]))+1
        return heights[i]
    H=max(map(height,range(len(parents))))
    order_only=math.sqrt(sum((height(i)/H-sum(points[i])/2)**2 for i in held)/len(held))
    return test(base)+test(fit)+[order_only,int(any(abs(x-3*tau)>math.pi for x in spans))]
out=[]
for n,irregular in ((12,False),(24,False),(48,False),(24,True)):
    for sigma in (0.,.02,.08):
        for shared in (False,True):
            runs=[trial(n,sigma,shared,irregular) for _ in range(40)]
            row=dict(n=n,irregular=irregular,sigma=sigma,shared=shared,trials=len(runs),held_events=(n-6)**2,
                     means=list(map(statistics.mean,zip(*runs))),sd=list(map(statistics.stdev,zip(*runs))))
            out.append(row)
            print(n,sigma,shared,*[round(x,5) for x in row['means']],flush=True)
assert all(r['means'][-1]==0 for r in out if r['n']==24 and r['sigma']==0)
Path(__file__).with_name('results.json').write_text(json.dumps(dict(seed=370919,columns=[
    'raw_time_rmse','raw_reference_rmse','fit_time_rmse','fit_reference_rmse','order_time_rmse','bad_phase_span'],rows=out),indent=2)+'\n')
