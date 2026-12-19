"""R59. Only local receiver residuals and free slab cycle ages enter the blind fit."""
from pathlib import Path
from collections import defaultdict
import hashlib,json,random,statistics,tempfile,subprocess
root=Path(__file__).resolve().parent

def detect(trace,sigma):
    threshold=max(.01*max(map(abs,trace)),5*sigma)
    return next((i for i,x in enumerate(trace) if abs(x)>=threshold and x!=0),None)
def calibration(readings):
    lo,hi=readings
    if lo is None or hi is None or hi<=lo:return None
    return (12/(hi-lo),8-12*lo/(hi-lo))
def decode(fit,age):
    if age is None or fit is None:return None
    return fit[0]*age+fit[1]

def describe(errors):
    obs=[e for e in errors if e!=None]
    return dict(n=len(errors),missed=len(errors)-len(obs),within=sum(e<=1 for e in obs),
                median=statistics.median(obs) if obs else None,mean=statistics.mean(obs) if obs else None,
                maximum=max(obs,default=None))

def analyze(data):
    ages={};records={};paths={};free={}
    for line in data.splitlines():
        tag,v,*a=line.split()
        v=float(v)
        if tag=='B':
            free[v]=list(map(float,a))
        elif tag=='C':
            x,y,*t=map(float,a)
            assert len(t)==501 and all(b>a for a,b in zip(t,t[1:]))
            ages[v]=t
            paths[v]=dict(start=x,end=y,cycles=t[-1])
        else:
            b,d,g,k=a[:4]
            records[v,int(b),int(d),float(g),int(k)]=list(map(float,a[4:]))
    assert len(records)==372
    rng=random.Random(5924)
    anchors=[];cells=[];predictions=[]
    for v in (0.,.35):
        for blank in (0,1):
            anchors_t=[detect(records[v,blank,d,.03,0],0.) for d in (8,20)]
            anchors_a=[ages[v][t] if t!=None else None for t in anchors_t]
            fit=calibration(anchors_a)
            tickfit=calibration(anchors_t)
            anchors.append(dict(v=v,blank=blank,times=anchors_t,ages=anchors_a,fit=fit))
            for sign in (1,-1):
                for sd in (0.,1e-6):
                    buckets=defaultdict(list)
                    for d in (11,14,17):
                        for g in (.01,.05):
                            for k in range(5):
                                wave=records[v,blank,d*sign,g,k]
                                for rep in range(8 if sd else 1):
                                    y=[x+rng.gauss(0,sd) for x in wave] if sd else wave
                                    t=detect(y,sd)
                                    age=ages[v][t] if t!=None else None
                                    pred=decode(fit,age)
                                    error=abs(pred-d) if pred!=None else None
                                    buckets['pilot' if k==0 else 'unknown'].append(error)
                                    buckets['kind'+str(k)].append(error)
                                    buckets[('pilot' if k==0 else 'unknown')+str(g)].append(error)
                                    if k==0:
                                        raw=decode(tickfit,t)
                                        buckets['tick_control'].append(abs(raw-d) if raw!=None else None)
                                    if not sd:
                                        predictions.append(dict(v=v,blank=blank,dist=d*sign,gain=g,k=k,t=t,age=age,
                                                             pred=pred,peak=max(map(abs,wave))))
                    cells.append(dict(v=v,blank=blank,sign=sign,sd=sd,stats={k:describe(a) for k,a in buckets.items()}))
    verdict={b:all(c['stats']['pilot']['within']>=.9*c['stats']['pilot']['n'] for c in cells if c['blank']==b and c['sd']) for b in (0,1)}
    def actual(v,d,g):
        previous,*baseline=free[v]
        trace=records[v,0,d,g,0]
        t=detect(trace,0.)
        vals=[a+b for a,b in zip(baseline,trace)]
        z=[previous]+[i-a/(b-a) for i,(a,b) in enumerate(zip(vals,vals[1:])) if a<0<=b]
        def phase(t):
            return next((j+(t-a)/(b-a) for j,(a,b) in enumerate(zip(z,z[1:])) if a<=t<b),None)
        return None if t==None or phase(t)==None else phase(t)-phase(0)
    actuals=[]
    for v in (0.,.35):
        fit=calibration([actual(v,d,.03) for d in (8,20)])
        for row in predictions:
            if row['v']!=v or row['blank'] or row['k']:continue
            d=row['dist']
            age=actual(v,d,row['gain'])
            pred=decode(fit,age)
            actuals.append(dict(v=v,d=d,gain=row['gain'],age=age,pred=pred,
                change=pred-row['pred'] if pred!=None else None))
    # Post hoc mirrored-motion experiment, same signed offsets under independent resets.
    mirror=[]
    rng=random.Random(5925)
    for blank in (0,1):
        times=[detect(records[.35,blank,d,.03,0],0.) for d in (8,20)]
        tickfit=calibration(times)
        fit=calibration([ages[.35][t] for t in times])
        for sign in (1,-1):
            buckets=defaultdict(list)
            for d in (11,14,17):
                for g in (.01,.05):
                    for k in range(5):
                        for rep in range(8):
                            picks=[]
                            for speed in (.35,-.35):
                                y=[x+rng.gauss(0,1e-6) for x in records[speed,blank,d*sign,g,k]]
                                t=detect(y,1e-6)
                                if t!=None:picks.append((ages[speed][t],t))
                            for q,cal in enumerate((fit,tickfit)):
                                pred=decode(cal,min((x[q] for x in picks),default=None))
                                err=abs(pred-d) if pred!=None else None
                                buckets[('pilot' if not k else 'unknown')+('_ticks' if q else '')].append(err)
            mirror.append(dict(blank=blank,sign=sign,stats={k:describe(a) for k,a in buckets.items()}))
    gaps=[row['age'] for row in predictions if row['v']==0 and row['blank']==0 and row['dist'] in (11,17)
             and row['gain']==.01 and row['k']==0]
    return dict(paths=paths,anchors=anchors,cells=cells,noiseless=predictions,passed=verdict,
                posthoc=mirror,perturbed_clock=actuals,trigger_offset=gaps[1]-gaps[0])
def main():
    sha=hashlib.sha256((root/'protocol.md').read_bytes()).hexdigest()
    assert sha==(root/'protocol.sha256').read_text().split()[0]
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'slab'
        subprocess.run(['c++','-O3','-std=c++17',str(root/'slab.cpp'),'-o',str(exe)],check=True)
        raw=subprocess.check_output([exe],text=True)
    out=analyze(raw)
    out.update(protocol_sha=sha,traces_sha=hashlib.sha256(raw.encode()).hexdigest())
    (root/'results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
