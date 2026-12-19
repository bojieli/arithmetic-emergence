from launch import jobs,etas
from statistics import median
import math,cmath,json,hashlib
from pathlib import Path
def unwrap(a):
    phase=[a[0]]
    for x,y in zip(a,a[1:]):phase.append(phase[-1]+math.remainder(y-x,math.tau))
    return phase
def filter_phase(r):
    y=[a[9]*cmath.exp(1j*a[8]) for a in r]
    A=[.5*(y[i]+(y[i+1]-y[i-1])/(2j*math.sin(1.3))) for i in range(1,len(r)-1)]
    C=unwrap([a[6] for a in r[1:-1]])
    return A,C
def calibration(r):
    A,C=filter_phase(r)
    assert len(A)==60
    P=unwrap([cmath.phase(a) for a in A])
    ph=sum(cmath.exp(1j*(p-c)) for p,c in zip(P[19:],C[19:]))/41
    m=sum(C)/60
    slope=sum((c-m)*p for c,p in zip(C,P))/sum((c-m)**2 for c in C)
    return dict(fixed=[1.,cmath.phase(ph)],frequency=[slope,sum(P)/60-slope*m],coherence=abs(ph))
def ops(eta,g):
    j=lambda x: x%5 if g==0 else min(x%5,(-x)%5) if g==1 else 1
    coeff=[abs((1-eta)+eta*cmath.exp(1j*math.tau*j(x)/5)) for x in range(5)]
    origins=[]
    for origin in range(5):
        outcomes=[];hits=[[] for _ in range(5)]
        for a in range(5):
            for b in range(5):
                p=[1,0,0,0,0]
                for h in (j(origin+a),-j(origin)):
                    for _ in range(b):p=[(1-eta)*p[k]+eta*p[(k-h)%5] for k in range(5)]
                assert abs(sum(p)-1)<1e-13
                hits[a*b%5].append(p[a*b%5])
                outcomes.append(dict(a=a,b=b,probs=p))
        origins.append(dict(origin=origin,success=sum(sum(z)/len(z) for z in hits)/5,outcomes=outcomes))
    z=[a['success'] for a in origins]
    return dict(eta=eta,g=g,mean=sum(z)/5,min=min(z),spread=max(z)-min(z),link_range=max(coeff)-min(coeff),origins=origins)
def process(phasefile):
    data={}
    for line in Path(phasefile+'.txt').read_text().splitlines():
        m,h,n,eta,p,x,c,g,d,v,e,t,*q=map(float,line.split())
        r=data.setdefault((eta,int(g),int(p),int(x),int(c),int(d),v,e),[])
        assert t==len(r) and len(q)==16 and all(map(math.isfinite,q))
        r.append(q)
    expected=set()
    for m,h,n,T,g,d,v,e,p,x,c,eta in jobs(phasefile):
        for s in ((1,-1) if v else (1,)):
            key=(eta,g,p,x,c,d,v,s*e)
            assert len(data[key])==T+1
            expected.add(key)
    assert set(data)==expected
    rows=[]
    for (eta,g,p,x,c,d,v,e),r in data.items():
        if not v or e<=0:continue
        rest=data[eta,g,p,0,0,0,0,.01]
        cal=calibration(rest[:62])
        t0=(len(r)-1)//2+1
        w=r[t0:-1]
        track=median(a[13]/a[11] for a in w)
        mass=median(a[13]/r[0][11] for a in w)
        selected='fixed' if cal['coherence']>=.5 else 'frequency'
        row=dict(eta=eta,g=g,p=p,x=x,relabel=c,axis=d,v=v,coherence=cal['coherence'],mode=selected,track=track,mass=mass,samples=[])
        for sign in (1,-1):
            arr=data[eta,g,p,x,c,d,v,e*sign]
            assert all(a[10:]==b[10:] for a,b in zip(r,arr))
            sample=arr[t0:-1]; N=len(sample)
            speed=(sample[-1][1-d]-sample[0][1-d])/(N-1)
            energy=sum(z[4]>=.70 for z in sample)/N
            A,C=filter_phase(arr);A=A[t0-1:];C=C[t0-1:]
            z=dict(sign=sign,speed=speed,energy=energy)
            for name in ('fixed','frequency'):
                m,b=cal[name]
                signed=[sign*(a*cmath.exp(-1j*(m*q+b))).real for a,q in zip(A,C)]
                hit=sum(u>0 for u in signed)/N;good=sum(u>.25 for u in signed)/N
                z[name]=dict(correct=hit,margin=good,passed=hit>=.99 and good>=.95)
            def clocks(record):
                amp,y=filter_phase(record)
                q=unwrap([cmath.phase(a) for a in amp])[t0-1:]
                y=y[t0-1:];amp=amp[t0-1:]
                def slope(vals):
                    mid=(len(vals)-1)/2
                    return sum((i-mid)*t for i,t in enumerate(vals))/sum((i-mid)**2 for i in range(len(vals)))
                delta=[u-cal['frequency'][0]*z for u,z in zip(q,y)]
                avg=sum(delta)/len(delta)
                m=slope(q);c0=slope(y)
                return dict(ratio=m/c0,tag=m,carrier=c0,rms=math.sqrt(sum((z-avg)**2 for z in delta)/N),adequate=sum(abs(u)>=.25 for u in amp)/N,max_step=max(abs(a-b) for vals in (q,y) for a,b in zip(vals,vals[1:])))
            z['rest']=clocks(rest);z['motion']=clocks(arr)
            z['mobile']=speed>=.75*v and energy>=.95 and track>=.50 and mass>=.25 and z[selected]['passed']
            z['clock']=z['mobile'] and all(abs(t['ratio']-1)>=.05 and min(t['carrier'],t['tag'])>0 and t['adequate']>=.95 and t['max_step']<2.8 for t in (z['rest'],z['motion'])) and abs(z['rest']['ratio']-z['motion']['ratio'])<=.01 and z['motion']['rms']<=.5
            row['samples'].append(z)
        for k in ('mobile','clock'):row[k]=all(a[k] for a in row['samples'])
        rows.append(row)
    return rows
if __name__=='__main__':
    curves=[];summary=[]
    for eta in etas:
        comp=[ops(eta,g) for g in range(3)];a=comp[0]
        curves+=comp
        sensitive=a['mean']>.21 and a['mean']-max(z['mean'] for z in comp[1:])>=.01
        q=dict(eta=eta,score=a['mean'],worst=a['min'],folded=comp[1]['mean'],spread=a['spread'],link_range=a['link_range'],sensitive=sensitive,reliable=a['min']>=.8)
        summary.append(q)
        print(q)
    Path('walks.json').write_text(json.dumps(curves,indent=1)+'\n')
    results={'walks':summary}
    for stage in ('screen','confirm'):
        if not Path(stage+'.txt').exists():continue
        rows=process(stage)
        results[stage]=rows
        results[stage+'_sha256']=hashlib.sha256(Path(stage+'.txt').read_bytes()).hexdigest()
        for a in rows:
            if a['g']==0 and a['axis']==1 and not a['x']:print(stage,a['eta'],a['p'],a['mode'],a['mobile'],a['clock'],*[round(x,4) for x in (a['track'],a['mass'],a['samples'][0]['motion']['ratio'])])
    if 'confirm' in results and 'screen' in results:
        joint=[]
        for q in summary:
            for prep in (0,1):
                a=[z for stage in ('screen','confirm') for z in results[stage] if z['g']==0 and z['axis']==1 and not z['relabel'] and z['p']==prep and z['eta']==q['eta']]
                assert len(a)==6
                mobile=all(z['mobile'] for z in a)
                joint.append(dict(eta=q['eta'],p=prep,mobile=mobile,clock=all(z['clock'] for z in a),joint=mobile and q['sensitive'],origins=sum(z['mobile'] for z in a[1:]),min_core=min(z['track'] for z in a[1:]),max_core=max(z['track'] for z in a[1:])))
        results['joint']=joint
    Path('results.json').write_text(json.dumps(results,indent=1,allow_nan=False)+'\n')
