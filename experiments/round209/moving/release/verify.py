from design import *
from observer import read,compare
from bisect import bisect_left
from cmath import phase
from statistics import fmean
from math import floor,remainder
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
beta=((1+1/r)/2)**2
def row_data(c,name,spectral):
    h=c['h'];R=round(4.5/h);B=round(4/h)
    data={}
    for line in Path(name+('.probe'if spectral else '.txt')).read_text().splitlines():
        if not line.startswith('L '):continue
        row=line.split();k=round(int(row[1])*h*10)
        x=list(map(float,row[2:]))
        assert len(x)==4*(2*R+1)+(0 if spectral else 2*(2*B+1))
        U={j-R:complex(x[4*j],x[4*j+1])for j in range(2*R+1)}
        D={j-R:beta*complex(x[4*j+2],x[4*j+3])for j in range(2*R+1)}
        W=x[4*(2*R+1):]
        weights={j-B:W[2*j:2*j+2]for j in range(2*B+1)}if W else {}
        data[k]=(U,D,weights)
    assert sorted(data)==list(range(270,421))
    return data
def linear(series,k):
    j=floor(k);a=k-j
    return series[j]*(1-a)+a*series[j+1]
def cubic(series,k):
    j=floor(k);a=k-j
    return (-a*(a-1)*(a-2)*series[j-1]+3*(1+a)*(a-1)*(a-2)*series[j]-3*(1+a)*a*(a-2)*series[j+1]+(1+a)*a*(a-1)*series[j+2])/6
def estimate(method,h,U,D):
    if method=='fixed':return dict(x=0.,v=0.,choices=1,amp=abs(U[0]))
    limit=round(3/h)
    grid=range(-limit,limit+1)
    G={i:(U[i-2]-8*U[i-1]+8*U[i+1]-U[i+2])/(12*h)for i in range(-limit-2,limit+3)}
    if method=='peak':
        j=max(grid,key=lambda j:(abs(U[j]),-abs(j)))
        a,b,c=[abs(U[i])**2 for i in (j-1,j,j+1)]
        if a-2*b+c>=0:return dict(fail='no spatial peak')
        z=j+.5*(a-c)/(a-2*b+c)
        if abs(z)>limit:return dict(fail='peak outside search')
        u=linear(U,z);v=-c2*(linear(G,z)/u).imag/(linear(D,z)/u).imag
        return dict(x=z*h,v=v,amp=abs(u),choices=1)
    F={i:(D[i].conjugate()*G[i]).imag for i in grid}
    candidates=[]
    for i in grid:
        if F[i]==0:z=i
        elif i==limit or F[i]*F[i+1]>0 or F[i+1]==0:continue
        else:z=i+F[i]/(F[i]-F[i+1])
        u=linear(U,z);g=linear(G,z);d=linear(D,z)
        if abs(u)<.1*max(abs(q) for i,q in U.items() if abs(i*h)<=4.25)or abs(d)<1e-14:continue
        v=-c2*(g/d).real
        if abs(v)<=.6*speed:candidates.append((abs(u),-abs(z),z*h,v))
    if not candidates:return dict(fail='no derivative root')
    a,_,x,v=max(candidates)
    return dict(x=x,v=v,amp=a,choices=len(candidates))
def extract(c,data,method,interp,stationary):
    step=c['h'];pred=estimate(method,step,*data[294][:2])
    if 'fail'in pred:return pred,None
    start,finish=(270,420)if stationary else (294,393)
    rec=[None]*421
    for j in range(start,finish+1):
        U,_,w=data[j];p=pred['x']+pred['v']*(j-294)/10
        if abs(p)>4:return dict(**pred,fail='aperture exit'),None
        y=interp(U,p/step)
        q=dict(x=p,signal=y)
        if w:q.update(zip(('intensity','charge'),w[(1 if p>=0 else -1)*floor(abs(p)/step+.5)]))
        rec[j]=dict(paths={'local':q},circQ=1.)
    return pred,rec
def gain(d,k):
    return tuple({i:k*q for i,q in z.items()}for z in d[:2])+d[2:]
def H(x,d,h):
    U,D,_=d
    y=linear(D,x/h)/linear(U,x/h)
    return y.real/(-y.imag)
def cross(target,values):
    roots=[]
    for j,(a,b)in enumerate(zip(values,values[1:])):
        if min(a,b)-1e-13<=target<=max(a,b)+1e-13:
            if abs(a-b)<1e-14:return []
            t=28.4+(j+(target-a)/(b-a))*.1
            if not roots or abs(t-roots[-1][0])>1.e-8:roots.append((t,.1/(b-a)))
    return roots
def prepare(c,d):
    p,tr=extract(c,d,'complex',linear,True)
    assert tr
    ref=line(tr[270:421],'local')
    assert ref[2]['lo']>0
    h=[H(tr[i]['paths']['local']['x'],d[i],c['h'])for i in range(284,305)]
    return dict(phase=ref[1],H=h,est=p)
def evaluate(c,d,ref,scale=1.):
    k=c['h'];s=estimate('complex',k,*gain(d[294],scale)[:2])
    if 'fail'in s:return dict(error='local estimator')
    z=s['x'];v=s['v'];h=H(z,gain(d[294],scale),k)
    x=[z+v*i*.1 for i in range(100)]
    if max(map(abs,x))>4:return dict(error='aperture')
    signals=[scale*linear(d[294+i][0],point/k)for i,point in enumerate(x)]
    phi=[0.]
    for a,b in zip(signals,signals[1:]):phi.append(phi[-1]+remainder(phase(a)-phase(b),tau))
    step=[b-a for a,b in zip(phi,phi[1:])]
    cal=ref['phase']
    def infer(level):
        if level<cal[0]or level+phi[-1]>cal[-1]or min(step)<=0 or max(step)>=pi:return None
        age=[]
        for q in phi:
            t=level+q
            if t<cal[0]or t>cal[-1]:return None
            j=max(1,bisect_left(cal,t));age.append((j-1+(t-cal[j-1])/(cal[j]-cal[j-1]))*.1)
        f=sqrt(1-v*v/c2)
        err=[age[j]-age[0]-j*.1*f for j in range(100)]
        ratios=[(j*.1-age[j]+age[0])/(j*.1*(1-f))for j in range(1,100)]
        return dict(start=age[0]+27.,ratio=ratios[-1],accepted=sum(.95<=q<=1.05 for q in ratios),
           min=min(ratios),max=max(ratios),rms=sqrt(fmean(a*a for a in err)),relative=max(map(abs,err))/(9.9*f),
           pass_time=.95<=ratios[-1]<=1.05 and max(map(abs,err))<.099*f)
    guesses=cross(h,ref['H'])
    blind=infer(linear(dict(enumerate(cal)),10*(guesses[0][0]-27.)))if len(guesses)==1 else None
    if scale!=1.:return dict(blind=blind,speed=v,position=z,fixed=infer(cal[24]),h=h)
    offsets=[infer(cal[24]+remainder(-phase(signals[0])-tau*j/16-cal[24],tau))for j in range(16)]
    return dict(blind=blind,speed=v,position=z,h=h,guesses=guesses,fixed=infer(cal[24]),offsets=offsets,original_success=sum(y!=None and y['pass_time']for y in offsets),original_missing=offsets.count(None))
import os,gzip,hashlib,tempfile
def verify(config):
    refs={};local={};stationary={};out={}
    for n,c in config.items():
        fine=c['d']==8;moving=bool(c['velocity'])
        a,stop=read(c,n,fine)
        assert not stop
        score=out[n]=dict(drift=max(abs(x['Q']/a[0]['Q']-1) for x in a))
        key=f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"
        if fine:
            s=json.loads(Path(n+'.spheres').read_text())
            raw=row_data(c,n,True)
            for t,v in s.items():
                a[int(t)]['paths']['charge'].update(v['charge'])
            est,line_data=extract(c,raw,'complex',linear,not moving)
            assert line_data!=None and len(s)==100
            for t,v in s.items():
                line_data[int(t)]['paths']['local'].update(v['complex'])
            score.update(estimate=est)
        if not moving:
            refs[key]=a
            if fine:local[key]=line_data;stationary[key]=prepare(c,raw)
            continue
        q=score['charge']=judge(c,refs[key],a,'charge',True)
        print(n,'charge',q['passes'],q['floor'],q['mean'],q['ratio'],q['accepted'])
        if fine:
            y=judge(c,local[key],line_data,'local',True)
            y.pop('resultant')
            blind=evaluate(c,raw,stationary[key])
            change=[]
            for g in (2j,-.4,exp(1.87j)*3.1):
                b=evaluate(c,raw,stationary[key],g)
                change.extend(abs(b[k]-blind[k])for k in ('speed','position','h'))
                for rule in ('blind','fixed'):
                    assert (b[rule]==None)==(blind[rule]==None)
                    if b[rule]:change.extend(abs(blind[rule][k]-b[rule][k])for k in ('ratio','relative','start'))
            score.update(local=y,phase=blind,gain_check=max(change))
            z=blind['blind']
            print(n,'local',y['passes'],y['floor'],y['mean'],y['ratio'],y['accepted'],'unknown phase',z['ratio'] if z else None,z['accepted'] if z else None,'offsets',blind['original_success'])
    return out
if __name__=='__main__':
    here=Path.cwd()
    for ln in Path('archive.sha256').read_text().splitlines():
        h,p=ln.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
    raw=json.loads(gzip.decompress(Path('data.gz').read_bytes()))
    config=json.loads(Path('cases.json').read_text())
    with tempfile.TemporaryDirectory()as td:
        os.chdir(td)
        for file,text in raw.items():
            assert Path(file).name==file
            Path(file).write_text(text)
        out=verify(config)
        os.chdir(here)
    Path('results.json').write_text(json.dumps(out,allow_nan=False,indent=1)+'\n')
