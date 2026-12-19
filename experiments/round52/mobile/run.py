from launch import jobs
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
def read(stage,partial=False):
    path=Path(stage+'.txt')
    if partial and not path.exists():path=Path(stage+'.txt.part')
    data={}
    for line in path.read_text().splitlines():
        m,h,n,g,d,v,e,t,*r=map(float,line.split())
        seq=data.setdefault((int(g),int(d),v,e),[])
        assert t==len(seq) and len(r)==16 and all(map(math.isfinite,r))
        seq.append(r)
    if not partial:
        expected=set()
        for m,h,n,T,g,d,v,e,div in jobs(stage):
            for sign in ((1,-1) if v else (1,)):
                expected.add((g,d,v,sign*e))
                assert len(data[g,d,v,sign*e])==T+1
        assert expected==set(data)
    return data
def slope(x):
    mid=(len(x)-1)/2
    return sum((i-mid)*z for i,z in enumerate(x))/sum((i-mid)**2 for i in range(len(x)))
def stats(r,cal,start,end):
    A,C=filter_phase(r);D=unwrap([cmath.phase(a) for a in A])
    A,C,D=[a[start-1:end] for a in (A,C,D)]
    N=len(C)
    dc=slope(C);dd=slope(D)
    delta=[q-cal['frequency'][0]*p for q,p in zip(D,C)]
    avg=sum(delta)/N
    values=dict(carrier=dc,tag=dd,ratio=dd/dc,rms=math.sqrt(sum((z-avg)**2 for z in delta)/N),adequate=sum(abs(u)>=.25 for u in A)/N,max_step=max(abs(q-p) for val in (C,D) for p,q in zip(val,val[1:])),min_filtered=min(map(abs,A)),min_carrier=min(a[7] for a in r[start:end+1]))
    return values,A,C
def analyze(data,start,end):
    rows=[]
    for (g,d,v,e),r in data.items():
        if v==0 or e<0 or (g,d,v,-e) not in data:continue
        rest=data[g,0,0,.01]
        cal=calibration(rest[:62])
        chosen='fixed' if cal['coherence']>=.5 else 'frequency'
        stationary=stats(rest,cal,start,end)[0]
        sample=r[start:end+1]
        track=median(u[13]/u[11] for u in sample)
        mass=median(u[13]/r[0][11] for u in sample)
        row=dict(g=g,d=d,v=v,eps=e,window=[start,end],mode=chosen,calibration=cal,track=track,mass=mass,rest=stationary,samples=[])
        dx,dw=((0,1),(1,0),(2**-.5,2**-.5))[d]
        for sign in (1,-1):
            z=data[g,d,v,sign*e]
            assert all(x[10:]==y[10:] for x,y in zip(z,r))
            arr=z[start:end+1];N=len(arr)
            drx=arr[-1][0]-arr[0][0];drw=arr[-1][1]-arr[0][1]
            speed=(dx*drx+dw*drw)/(N-1)
            side=abs(dw*drx-dx*drw)/(N-1)
            speeds=[math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(arr,arr[1:])]
            P=sum(math.sqrt(max(0,1-s*s/1.01)) for s in speeds)/(N-1) if g!=1 else None
            energy=sum(a[4]>=.7 for a in arr)/N
            motion,A,C=stats(z,cal,start,end)
            q=dict(sign=sign,speed=speed,side=side,max_speed=max(speeds),P=P,energy_share=energy,min_energy=min(a[4] for a in arr),min_internal=min(a[5] for a in arr),max_energy_drift=max(abs(a[2]/z[0][2]-1) for a in arr),motion=motion,carrier=motion['carrier']/stationary['carrier'],tag=motion['tag']/stationary['tag'],position_end=[z[end][0],z[end][1]])
            for name in ('fixed','frequency'):
                m,b=cal[name]
                signed=[sign*(u*cmath.exp(-1j*(m*a+b))).real for u,a in zip(A,C)]
                assert len(signed)==N
                hit=sum(u>0 for u in signed)/N;good=sum(u>.25 for u in signed)/N
                q[name]=dict(correct=hit,margin=good,minimum=min(signed),passed=hit>=.99 and good>=.95)
            q['mobile']=speed>=.75*v and energy>=.95 and track>=.5 and mass>=.25 and q[chosen]['passed']
            q['clock']=q['mobile'] and all(abs(t['ratio']-1)>=.05 and min(t['carrier'],t['tag'])>0 and t['adequate']>=.95 and t['max_step']<2.8 for t in (motion,stationary)) and abs(stationary['ratio']-motion['ratio'])<=.01 and motion['rms']<=.5
            row['samples'].append(q)
        for k in ('mobile','clock'):row[k]=all(a[k] for a in row['samples'])
        a=row['samples'][0]
        print(g,d,v,start,row['mode'],row['mobile'],row['clock'],*[f'{q:.6g}' if q!=None else '-' for q in (track,mass,a['speed'],a['energy_share'],a['P'],a['carrier'],a['tag'],a['motion']['ratio'],stationary['ratio'],a[chosen]['minimum'],a['motion']['rms'])])
        rows.append(row)
    return rows
if __name__=='__main__':
    out=dict(sha256={})
    for stage in ('primary','heldout','half','large'):
        path=Path(stage+'.txt')
        if not path.exists():continue
        print(stage)
        data=read(stage)
        out['sha256'][stage]=hashlib.sha256(path.read_bytes()).hexdigest()
        out[stage]=analyze(data,61,119)
        if stage=='large':out['late']=analyze(data,121,179)
    Path('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
