from pathlib import Path
from math import *
from statistics import fmean
from cmath import phase
from bisect import bisect_left
from design import jobs
import json
paths=('nominal','drift','charge','intensity','axis','projected')
def read(c,name,spectral=False):
    lines=Path(name+('.spec' if spectral else '.txt')).read_text().splitlines();data=[];stop=None
    L=c['period'];h=c['h'];time=0;unwrapped=[None]*3
    for line in lines:
        if line.startswith('STOP'):
            stop=int(line.split()[1]);break
        v=list(map(float,line.split()[0 if spectral else 1:]))
        assert len(v)==(23 if spectral else 49) and all(map(isfinite,v))
        assert v[0]==len(data)*c['spacing']
        t=v[0]*h;I,Q,P=v[1:4];j=4 if spectral else 11
        ell=18 if spectral else 41
        at=v[j:j+2]+[v[ell]]
        for k,z in enumerate(at):
            u=unwrapped[k]
            unwrapped[k]=z if u is None else u+remainder(z-u,L)
        pp=[c['nominal']*(t-30),c['origin']+c['drift']*t,*unwrapped[:2],0.,unwrapped[2]]
        scan={}
        for i,key in enumerate(paths):
            pos=pp[i];x=ell+2 if i==5 else j+4+2*i
            r=dict(x=pos,signal=complex(v[x],v[x+1]))
            if not spectral and i!=4:
                a=45 if i==5 else 25+4*i
                r.update(intensity=v[a],charge=v[a+1],momentum=v[a+2],negative=v[a+3])
            scan[key]=r
        wt=dict(t=t,I=I,Q=Q,P=P,circQ=v[j+2],circI=v[j+3],paths=scan,circP=v[ell+1],Qt=v[22 if spectral else 7])
        if not spectral:wt.update(negative=v[4]/Q,mu=v[5],mu2=v[6],raw=v[7],action=v[8],peak=v[9]*c['h']/.2,mu_peak=v[10])
        data.append(wt)
    assert stop is not None or data[-1]['t']==c['T']
    return data,stop
def pathinfo(c,a,key,last=75):
    z=[r['paths'][key] for r in a[:last+1]]
    u=[r['signal'] for r in z];X=[r['x'] for r in z];ages=[0.];phi=[0.];vel=[]
    for j in range(1,len(z)):
        dt=a[j]['t']-a[j-1]['t']
        v=(X[j]-X[j-1])/dt;vel.append(v)
        ages.append(ages[-1]+dt*sqrt(max(0.,1-(v/c['c'])**2)))
        phi.append(phi[-1]+remainder(phase(u[j-1])-phase(u[j]),tau))
    ok=max(map(abs,vel))<c['c']
    stats=dict(start=X[0],end=X[-1],mean_velocity=(X[-1]-X[0])/a[len(z)-1]['t'],
         min_velocity=min(vel),max_velocity=max(vel),timelike=ok,minimum_amplitude=min(map(abs,u)),
         min_over_max=min(map(abs,u))/max(map(abs,u)),end_phase=phi[-1],end_age=ages[-1] if ok else None,
         min_phase_step=min(y-x for x,y in zip(phi,phi[1:])),max_phase_step=max(y-x for x,y in zip(phi,phi[1:])),
         wraps=sum(abs(remainder(x,c['period'])-remainder(y,c['period']))>.5*c['period'] for x,y in zip(X,X[1:])))
    return phi,ages,stats
def timing(c,rest,moving,key):
    dt=c['cadence'];N=round(30/dt)
    assert len(rest)>N and len(moving)>N
    ref,_,r=pathinfo(c,rest,key,round(32/dt))
    ph,target,m=pathinfo(c,moving,key,N)
    valid=r['min_phase_step']>0 and 0<=min(ph) and max(ph)<=ref[-1]
    out=dict(reference=r,moving=m,invertible=valid)
    if valid:
        cal=[]
        for z in ph:
            j=max(1,bisect_left(ref,z))
            cal.append(dt*(j-1+(z-ref[j-1])/(ref[j]-ref[j-1])))
        def metric(x):
            err=[y-t for y,t in zip(cal,x)]
            mx=max(map(abs,err))
            return dict(endpoint=err[-1],maximum=mx,relative=mx/x[-1],rms=sqrt(fmean(t*t for t in err)),passes=mx<.01*x[-1])
        lab=[a['t'] for a in moving[:len(cal)]]
        out.update(age=cal[-1],classical=metric(lab))
        if m['timelike']:
            leading=[0.]
            for a,b in zip(target,target[1:]):leading.append(leading[-1]+.5*dt*(1+((b-a)/dt)**2))
            out.update(path=metric(target),leading=metric(leading))
        def sample(i):
            td=lab[i]-target[i] if m['timelike'] else None
            obs=lab[i]-cal[i]
            return dict(t=lab[i],age=cal[i],delay=obs,predicted=td,ratio=obs/td if td and abs(td)>1e-12 else None)
        rows=[sample(i) for i in range(1,N+1)]
        out['samples']=[sample(int(floor(t/dt+.5-1e-9))) for t in [5,10,15,20,25,28,29,30]]
        out['delay_summary']=dict(positive=fmean(x['delay']>0 for x in rows),flips=[b['t'] for a,b in zip(rows,rows[1:]) if (a['delay']>0)!=(b['delay']>0)],
           ratio_pass=fmean(.95<=x['ratio']<=1.05 for x in rows if x['ratio']!=None) if rows[-1]['ratio']!=None else None,
           smallest=min(x['delay'] for x in rows),largest=max(x['delay'] for x in rows))
        ratio=rows[-1]['ratio']
        if key!='axis' and 'charge' in rest[N]['paths'][key]:
            floors=[a[N]['paths'][key][label] for a in [rest,moving] for label in ['intensity','charge']]
            out.update(floor=min(floors),passes=bool(m['timelike'] and ratio!=None and .95<=ratio<=1.05 and m['min_phase_step']>0 and out['path']['passes'] and min(floors)>.5))
    return out
def compare(x,y):
    out=dict(power=max(abs(a['I']/b['I']-1) for a,b in zip(x,y)),
         action=max(abs(a['Q']/b['Q']-1) for a,b in zip(x,y)),
         momentum=max(abs(a['P']/b['P']-1) for a,b in zip(x,y)),
         circQ=max(abs(a['circQ']-b['circQ']) for a,b in zip(x,y)))
    out['projectedQ']=max(abs(a['Qt']-b['Qt']) for a,b in zip(x,y))/y[0]['Qt']
    out['circP']=max(abs(a['circP']-b['circP']) for a,b in zip(x,y))
    out['signal']={}
    for k in paths:
        val=[a['paths'][k]['signal'] for a in x];ref=[b['paths'][k]['signal'] for b in y]
        out['signal'][k]=max(abs(z-w) for z,w in zip(val,ref))/max(map(abs,ref))
    return out
def metrics(c,a,stop):
    end=min(len(a),76)
    u=dict(config=c,stop=stop,last=a[-1]['t'],peak=max(x['peak'] for x in a),
      max_mu=max(x['mu_peak'] for x in a),max_negative=max(x['negative'] for x in a),
      max_negative30=max(x['negative'] for x in a[:end]),max_mean=max(abs(x['mu']) for x in a),
      action=max(abs(x['Q']/a[0]['Q']-1) for x in a),canonical_vs_slice=max(abs(x['Q']-x['action']) for x in a)/a[0]['Q'],
      minimum_circQ=min(x['circQ'] for x in a),minimum_circP=min(x["circP"] for x in a),minimum_circI=min(x['circI'] for x in a),
      success={})
    for key in paths:
        if key=="axis":continue
        z=[p['paths'][key] for p in a]
        passed=[min(p['charge'],p['intensity'])>.5 for p in z]
        times=[a[j]['t'] for j,v in enumerate(passed) if v]
        intervals=[]
        for i,b in enumerate(passed):
            if b and (not i or not passed[i-1]):intervals.append([a[i]['t']])
            if b and (i==len(passed)-1 or not passed[i+1]):intervals[-1].append(a[i]['t'])
        u['success'][key]=dict(first=min(times,default=None),last=max(times,default=None),intervals=intervals,
             at30=passed[75] if len(a)>=76 else None,peakI=max(p['intensity'] for p in z),peakQ=max(p['charge'] for p in z),
             peakI_time=a[max(range(len(z)),key=lambda j:z[j]['intensity'])]['t'],
             peakQ_time=a[max(range(len(z)),key=lambda j:z[j]['charge'])]['t'],
             trajectory=pathinfo(c,a,key,len(a)-1)[2],
             snapshots=[{**{k:v for k,v in p.items() if k!='signal'},'time':a[j]['t'],'amp':abs(p['signal']),'arg':phase(p['signal'])} for j,p in enumerate(z) if j in (0,25,50,65,70,75,80,85,100,125,150)])
    return u
def predicted(j):
    z=jobs(j);data={}
    a=read(z[f'h{j}k0g0'],f'h{j}k0g0',True)[0]
    for name,c in z.items():
        if c['gamma'] or not c['carrier']:continue
        b=read(c,name,True)[0]
        data[name]={key:timing(c,a,b,key) for key in paths}
    return data
if __name__=='__main__':
    d={}
    for j in [*range(6),9,10,11]:d.update(predicted(j))
    Path('spectral_timing.json').write_text(json.dumps(d,indent=1)+'\n')
    for j,tr in d.items():
        for k,v in tr.items():
            p=v.get('path',{});b=v.get('classical',{})
            print(j,k,v['moving']['mean_velocity'],v.get('age'),p.get('relative'),b.get('relative'),v['moving']['min_phase_step'],v['samples'][-1]['ratio'],v['delay_summary']['positive'])
