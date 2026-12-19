"""Apply the locked two-stage directional decisions using Python standard library."""
import sys,math,json,hashlib
from pathlib import Path
from launch import jobs
def read(stage):
    result={}
    for line in Path(stage+'.txt').read_text().splitlines():
        x,y,w,g,d,v,e,t,*u=map(float,line.split())
        assert len(u)==10 and all(map(math.isfinite,u))
        r=result.setdefault((int(g),int(d),v,e),[])
        assert t==len(r)
        r.append(u)
    cases=jobs(stage)
    assert len(result)==len(cases)
    for m,h,n,T,g,d,v,e in cases:assert len(result[g,d,v,e])==T+1
    return result
def phase(r,k):
    a=[r[0][k]]
    for x,y in zip(r,r[1:]):a.append(a[-1]+math.remainder(y[k]-x[k],math.tau))
    return a
def fit(y):
    mid=(len(y)-1)/2
    slope=sum((i-mid)*v for i,v in enumerate(y))/sum((i-mid)**2 for i in range(len(y)))
    return slope,sum(y)/len(y)-mid*slope
def fraction(a):return sum(a)/len(a)
def measure(r,z,d,v,s,forecast):
    start=61
    r=r[start:];z=z[start:]
    dx,dw=[(0,1),(1,0),(math.sqrt(.5),math.sqrt(.5))][d]
    X,W=[r[-1][k]-r[0][k] for k in (0,1)]
    speed=(dx*X+dw*W)/(len(r)-1)
    side=abs(dw*X-dx*W)/(len(r)-1)
    core=fraction([q[4]>=.70 and q[5]>=.70 for q in r])
    transport=speed>=.75*v and side<=.1*v and core>=.95
    m,b=forecast
    margin=[s*q[9]*math.cos(q[8]-b-m*t) for t,q in enumerate(r,start)]
    correct=fraction([u>0 for u in margin])
    robust=fraction([u>.25 for u in margin])
    binary=correct>=.99 and robust>=.95
    amps=fraction([min(p[7],p[9],q[7],q[9])>=.25 for p,q in zip(r,z)])
    speeds=[math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(r,r[1:])]
    rest_max=max(math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(z,z[1:]))
    vmax=max(rest_max,max(speeds))
    P=fraction([math.sqrt(max(0,1-u*u)) for u in speeds])
    ps=[phase(q,k) for q in (r,z) for k in (6,8)]
    maxstep=max(abs(x-y) for p in ps for x,y in zip(p,p[1:]))
    slopes=[fit(p)[0] for p in ps]
    c=slopes[0]/slopes[2]
    t=slopes[1]/slopes[3]
    clock=amps>=.95 and vmax<1 and maxstep<2.8 and min(slopes)>0 and max(abs(c-P),abs(t-P))<=.01 and abs(c-t)<=.005
    return dict(sign=s,transport=transport,binary=binary,clock=clock,speed=speed,side=side,core=core,
        min_energy_core=min(q[4] for q in r),min_tag_core=min(q[5] for q in r),
        final_tag_core=r[-1][5],final_X=r[-1][0],final_W=r[-1][1],
        correct=correct,robust=robust,min_margin=min(margin),amps=amps,maxstep=maxstep,max_speed=vmax,
        P_clipped=P,slopes=slopes,carrier=c,tag=t,differential=t-c)
def run(stage):
    screen=read('screen')
    data=screen if stage=='screen' else read(stage)
    rows=[]
    for (g,d,v,e),r in data.items():
        if v==0 or e!=.003:continue
        forecast=fit(phase(screen[g,d,v,.01][:61],8))
        samples=[measure(data[g,d,v,s*.003],data[g,0,0,s*.003],d,v,s,forecast) for s in (1,-1)]
        rank=[sum(a[q] for a in samples for q in ('transport','binary','clock')),min(a['core'] for a in samples),min(a['robust'] for a in samples),v]
        rows.append(dict(mode=g,axis=d,v=v,forecast=forecast,samples=samples,rank=rank,passed=rank[0]==6))
        a=samples[0]
        print(g,d,v,rank[0],*[round(a[k],5) for k in ('speed','core','min_tag_core','robust','carrier','tag','P_clipped')],a['transport'],a['binary'],a['clock'])
    winners=[]
    if stage=='screen':
        for g in range(4):
            for d in range(3):
                win=max((a for a in rows if a['mode']==g and a['axis']==d),key=lambda q:q['rank'])
                winners.append({k:win[k] for k in ('mode','axis','v','rank','passed')})
    else:winners=json.load(open('screen.json'))['winners']
    symmetry=[]
    for (g,d,v,e),r in data.items():
        if g==3 and d==0 and v and (g,1,v,e) in data:
            s=data[g,1,v,e]
            err=max(max(abs(p[1]-q[0]),abs(p[0]-q[1]),abs(p[4]-q[4]),abs(p[5]-q[5]),abs(math.remainder(p[8]-q[8],math.tau))) for p,q in zip(r,s))
            symmetry.append(dict(v=v,eps=e,max_error=err))
    print('symmetry',symmetry)
    obj=dict(stage=stage,raw_sha256=hashlib.sha256(Path(stage+'.txt').read_bytes()).hexdigest(),trajectories=len(data),runs=rows,winners=winners,symmetry=symmetry)
    Path(stage+'.json').write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':run(sys.argv[1])
