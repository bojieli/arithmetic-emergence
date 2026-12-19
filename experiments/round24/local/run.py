from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import math as m,cmath,subprocess,tempfile,json,os,random
origins=(0,.25,-.25)
def wrap(x):return m.remainder(x,m.tau)
def cubic(a,z):
    i=int(z);u=z-i
    x,y,f,g=a[i-1:i+3]
    return y+u*((f-x)/2+u*((x+f)/2-y)+(u*u-1)*(g-3*f+3*y-x)/6)
def record(n,r,L,v,sub):
    raw=subprocess.check_output([exe,*map(str,(n,sub,r,L,v))],text=True)
    t=list(zip(*[list(map(float,s.split())) for s in raw.splitlines()]))
    result=[]
    for j in (0,2,4):
        u=[complex(x,y) for x,y in zip(t[j],t[j+1])]
        launch=u.pop(0)
        i=max(range(len(u)),key=lambda x:abs(u[x]))
        assert 2<i<len(u)-3
        a,b,c=[abs(x)**2 for x in u[i-1:i+2]]
        peak=i+.5*(a-c)/(a-2*b+c)
        result.append((u,launch,peak))
    return result
def global_reference(n,r,L,v,sub):
    raw=subprocess.check_output([ref,*map(str,(n,sub,r,L,2,1,v,1))],text=True)
    t,d,x,y,*_=zip(*[list(map(float,s.split())) for s in raw.splitlines()])
    i=next(i for i,s in enumerate(d) if abs(s)>=L)-1
    lo,hi=i,i+1
    for _ in range(40):
        z=(lo+hi)/2
        if abs(cubic(d,z))<L:lo=z
        else:hi=z
    return cubic(t,z),m.atan2(cubic(y,z),cubic(x,z))
def pair(params):
    n,r,L,sub=params;inv=n*sub
    p=record(n,r,L,.5,sub);q=record(n,r,L,-.5,sub)
    gp=global_reference(n,r,L,.5,sub);gq=global_reference(n,r,L,-.5,sub)
    d=dict(n=n,r=r,L=L,sub=sub,global_phase=wrap(gp[1]-gq[1]),global_delay=gp[0]-gq[0],global_time=(gp[0]+gq[0])/2,local=[])
    for offset,(x,x0,a),(y,y0,b) in zip(origins,p,q):
        mid=(a+b)/2
        angle=lambda z,w:cmath.phase(z*w.conjugate())
        phi0=angle(x0,y0);peak=angle(cubic(x,a),cubic(y,b));common=angle(cubic(x,mid),cubic(y,mid))
        fixed=angle(x[L*inv],y[L*inv])
        noise_timing={}
        for jitter in (.01,.05):
            noise_timing[str(jitter)]=[angle(cubic(x,mid+sign*jitter*inv),cubic(y,mid-sign*jitter*inv)) for sign in (1,-1)]
        slope=lambda a:angle(cubic(a,mid+1),cubic(a,mid-1))*inv/2
        amp_trials=[]
        if n==16 and sub==4 and offset==0:
            rng=random.Random(12839+r*1000+L)
            def noisy_peak(trace,peak):
                start=round(peak)-inv;u=[abs(z)**2+rng.gauss(0,.01) for z in trace[start:start+2*inv+1]]
                i=max(range(1,len(u)-1),key=u.__getitem__)
                left,best,right=u[i-1:i+2]
                return start+i+.5*(left-right)/(left-2*best+right)
            for trial in range(200):
                aa=noisy_peak(x,a);bb=noisy_peak(y,b);mm=(aa+bb)/2
                amp_trials.append([angle(cubic(x,aa),cubic(y,bb)),angle(cubic(x,mm),cubic(y,mm))])
        d['local'].append(dict(amp_trials=amp_trials,offset=offset,delay=(a-b)/inv,time=L+mid/inv,initial=phi0,peak=peak,common=common,corrected=wrap(common-phi0),peak_corrected=wrap(peak-phi0),fixed=fixed,timing=noise_timing,slope=[slope(x),slope(y)],sampled=angle(x[round(a)],y[round(b)]),strength=min(abs(cubic(x,mid)),abs(cubic(y,mid)))))
    return d
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'detector';ref=Path(d)/'ref'
    for out,src in [(exe,'local.cpp'),(ref,'benchmark.cpp')]:
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name(src),'-o',out],check=True)
    with ThreadPoolExecutor(3) as pool:
        records=list(pool.map(pair,[(n,r,L,sub) for n,sub in [(4,4),(8,4),(16,4),(16,8)] for r in range(12) for L in (27,28)]))
def evaluate(records):
    allrows=[]
    for n,sub in [(4,4),(8,4),(16,4),(16,8)]:
        data=[r for r in records if r['n']==n and r['sub']==sub]
        book=[[wrap(-2*L*n*m.atan(.5*n*m.sin(m.tau*r/(12*n*n)))) for L in (27,28)] for r in range(12)]
        def estimate(a,b):
            return min(range(12),key=lambda j:wrap(a-book[j][0])**2+wrap(b-book[j][1])**2)
        for i,dx in enumerate(origins):
            subset=[r['local'][i] for r in data]
            kinds=['sampled','peak','peak_corrected','common','fixed','corrected'] if i else ['global_phase','sampled','peak','common','fixed','corrected']
            for kind in kinds:
                values=[r['global_phase'] for r in data] if kind=='global_phase' else [r[kind] for r in subset]
                err=max(abs(wrap(a-book[j//2][j%2])) for j,a in enumerate(values))
                estimates=[estimate(*values[2*j:2*j+2]) for j in range(12)]
                noisy=[]
                if n==16 and sub==4 and i in (0,1) and kind in ('global_phase','peak','common','corrected'):
                    for sigma,sd in [(.05,0),(.2,0),(0,.01),(0,.05),(.05,.05)]:
                        if kind=='global_phase' and sd:continue
                        rng=random.Random(541632)
                        good=0
                        for j in range(12):
                            for trial in range(200):
                                z=[]
                                for k in (2*j,2*j+1):
                                    sp,sq=subset[k]['slope']
                                    p,q,p0,q0,u,w=[rng.gauss(0,1) for _ in range(6)]
                                    z.append(values[k]+sigma*(p-q-(p0-q0 if kind=='corrected' else 0))+sd*(sp*u-sq*w))
                                good+=estimate(*z)==j
                        noisy.append(dict(phase=sigma,time=sd,hits=good,total=2400))
                if n==16 and sub==4 and i==0 and kind in ('peak','common'):
                    idx=int(kind=='common')
                    hits_amp=sum(estimate(subset[2*j]['amp_trials'][rep][idx],subset[2*j+1]['amp_trials'][rep][idx])==j for j in range(12) for rep in range(200))
                    noisy.append(dict(intensity=.01,hits=hits_amp,total=2400))
                hits=sum(j==k for j,k in enumerate(estimates))
                if sub==4 and (i==0 or n==16):print(n,dx,kind,hits,round(err,6),[x['hits'] for x in noisy])
                allrows.append(dict(n=n,sub=sub,offset=dx,kind=kind,hits=hits,estimates=estimates,max_error=err,noisy=noisy))
    return allrows
scores=evaluate(records)
for d in records:
    for z in d['local']:del z['amp_trials']
assert all(x['hits']==12 for x in scores if x['kind']=='common' and x['offset']==0)
Path(__file__).with_name('results.json').write_text(json.dumps(dict(records=records,scores=scores),indent=1)+'\n')
