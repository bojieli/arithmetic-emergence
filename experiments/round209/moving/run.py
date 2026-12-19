from settings import *
from observer import read,compare
from submit import check
from bisect import bisect_left
from cmath import phase
from statistics import fmean
from math import remainder
import sys
paths=('charge','projected','nominal','intensity','axis')
def line(a,key):
    signals=[row['paths'][key]['signal']for row in a]
    x=[row['paths'][key]['x']for row in a]
    phi=[-phase(signals[0])]
    for y,z in zip(signals,signals[1:]):phi.append(phi[-1]+remainder(phase(y)-phase(z),tau))
    intervals=[y-x for x,y in zip(phi,phi[1:])]
    return x,phi,dict(minamp=min(map(abs,signals)),maxamp=max(map(abs,signals)),lo=min(intervals),hi=max(intervals))
def judge(c,stationary,moving,key,full):
    _,ref,cal=line(stationary[270:421],key)
    x,m,mark=line(moving[294:394],key)
    delta=remainder(m[0]-ref[24],tau)
    m=[p-m[0]+delta+ref[24]for p in m]
    velocity=[10*(b-a) for a,b in zip(x,x[1:])]
    valid=cal['lo']>0 and min(m)>=ref[0] and max(m)<=ref[-1]
    linell=min(r['circQ']for a in (stationary,moving)for r in a[294:394])
    row=dict(cal=cal,clock=mark,start=x[0],end=x[-1],offset=delta,ambiguous=abs(delta)>pi-.2,
         mean=fmean(velocity),min_v=min(velocity),max_v=max(velocity),resultant=linell,valid=valid,passes=False)
    if full:
        sphere='drift' if key=='axis'else key
        floor=[min(r['paths'][sphere][q]for r in (moving[t],stationary[t])for q in ('charge','intensity'))for t in range(294,394)]
        row.update(floor=min(floor),floor_index=294+floor.index(min(floor)),minimum_passes=sum(u>.5 for u in floor),floor_at=[floor[j]for j in (0,9,90,99)])
    if not valid or max(map(abs,velocity))>=speed:return row
    ages=[]
    for p in m:
        j=max(1,bisect_left(ref,p))
        ages.append(.1*(j-1+(p-ref[j-1])/(ref[j]-ref[j-1]))+27.)
    age=[t-ages[0]for t in ages]
    path=[0.];quad=[0.]
    for v in velocity:
        path.append(path[-1]+.1*sqrt(1-v*v/c2))
        quad.append(quad[-1]+.1*(1-.5*v*v/c2))
    def stats(values):
        err=[t-u for t,u in zip(age,values)]
        return dict(maximum=max(map(abs,err)),rms=sqrt(fmean(t*t for t in err)),relative=max(map(abs,err))/values[-1],endpoint=err[-1])
    lab=[.1*j for j in range(100)]
    dp=[a-b for a,b in zip(lab,path)]
    dt=[a-b for a,b in zip(lab,age)]
    q=[z/p if p>1e-12 else None for z,p in zip(dt,dp)]
    row.update(rest_start=ages[0],rest_end=ages[-1],measured=dt[-1],predicted=dp[-1],ratio=q[-1],
           proper=stats(path),leading=stats(quad),classical=stats(lab),
           history=[[j+294,dt[j],dp[j],q[j]]for j in range(100)],positive=sum(y>0 for y in dt[1:]),
           min_ratio=min((z for z in q if z!=None),default=None),max_ratio=max((z for z in q if z!=None),default=None),
           accepted=sum(z is not None and .95<=z<=1.05 for z in q))
    check=(linell>.2 and mark['lo']>0 and mark['hi']<pi and cal['hi']<pi and not row['ambiguous'] and row['proper']['relative']<.01 and q[-1]!=None and .95<=q[-1]<=1.05)
    row.update(timing_pass=check,passes=check and row['floor']>.5 if full else None)
    return row
def scores(spectral=False):
    data={};trials={};pairs={};unrun=[];tests={};deviations={}
    for j in range(5 if spectral else 4):
        for name,c in jobs(j).items():
            if spectral and c['gamma']:continue
            if not Path(name+('.spec'if spectral else '.txt')).exists():
                unrun.append(name);continue
            if not spectral:assert json.loads(Path(name+'.json').read_text())==c
            a,stop=read(c,name,spectral)
            if stop!=None:
                trials[name]=dict(config=c,failed=stop);continue
            data[name]=a
            z=trials[name]=dict(config=c,Q=a[0]['Q'],drift=max(abs(x['Q']/a[0]['Q']-1)for x in a))
            if not spectral:
                z.update(negative=max(x['negative']for x in a),peak=max(x['peak']for x in a),mu=max(x['mu_peak']for x in a))
                if not c['gamma']:
                    v=compare(a,read(c,name,True)[0]);balls=json.loads(Path(name+'.ball').read_text())
                    errors=[]
                    for t,b in balls.items():
                        for key,values in b.items():
                            source=a[round(float(t)*10)]['paths']['drift'if key=='axis'else key]
                            errors.extend(abs(values[label]-source[label]) for label in ('intensity','charge','momentum','negative'))
                    v.update(sphere=max(errors),ok=max(errors)<1e-7 and v['action']<1e-8 and max(v['signal'].values())<1e-7)
                    tests[name]=v
                else:deviations[name]=compare(a,data[name[:-2]+'0'])
            if not c['velocity']:continue
            key=f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"
            if key not in data:continue
            y=pairs[name]={k:judge(c,data[key],a,k,not spectral) for k in paths}
            r=y['charge']
            print(name,r.get('timing_pass'),r.get('floor'),*[round(r[k],6) if r.get(k)!=None else None for k in ('mean','ratio','min_ratio','max_ratio','accepted')])
    return dict(spectral=spectral,trials=trials,pairs=pairs,unrun=unrun,tests=tests,deviations=deviations)
if __name__=='__main__':
    check()
    flag='free'in sys.argv
    d=scores(flag)
    Path('linear.json'if flag else 'results.json').write_text(json.dumps(d,indent=1,allow_nan=False)+'\n')
    assert all(w['ok']for w in d['tests'].values())
