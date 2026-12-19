from math import *
from cmath import exp,phase
from pathlib import Path
from statistics import fmean
from bisect import bisect_left
from random import Random
from hashlib import sha256
from functools import lru_cache
import tempfile,json,gzip,os,sys
K0=.20890894205034952
C=12*(1+K0)
A=84.79318771573914;B=35.209983648649875
r=1+.04*(.2*log(A)-.8)
z=((1+1/r)/2)**2*(1+r*r)/2
c2=z*(1+K0);speed=sqrt(c2);mass=sqrt(z*K0*(5-sqrt(5))/2)
def leg(n,a,b):
    out=[]
    for j in range(n):
        x=cos(pi*(j+.75)/(n+.5))
        for _ in range(20):
            s,t=1.,x
            for l in range(2,n+1):s,t=t,((2*l-1)*x*t-(l-1)*s)/l
            deriv=n*(s-x*t)/(1-x*x)
            z=x-t/deriv
            if abs(z-x)<2e-16:break
            x=z
        out.append(((a+b+(b-a)*x)*.5,(b-a)/((1-x*x)*deriv*deriv)))
    return out
cut=tau/5;focus=34.35
def map_profile():
    result=json.loads(Path('recipe.json').read_text());eig=result['roots'][-1]
    wz=[(x,hypot(mass,speed*x),sqrt(b)*a)for (x,b),a in zip(leg(72,0.,cut),result['weights'])]
    ts=(4.95,4.05);data=[]
    for r,d in leg(32,0.,4.):
        data.append((r,[d/(pi*eig)*fsum(a*sin(x*r)*f(t*w)for x,w,a in wz)for t in ts for f in (cos,sin)]))
    def value(p):
        omega=hypot(mass,speed*p)
        a,b,c,d=[f(t*omega)for t in ts for f in (cos,sin)]
        return fsum((sin(p*r)/p if p else r)*(a*z[0]+b*z[1]+c*z[2]+d*z[3])for r,z in data)
    return value
profile=map_profile()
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
T=[(j-49.5)/10 for j in range(100)]
F={'offset':[1.]*100,'tilt':[t/4.95 for t in T],'bend':[0.]+[sin(pi*j/99) for j in range(1,99)]+[0.]}
ends=[9,49,90,99]
def path_age(x,j):
    return .1*fsum(sqrt(1-100*(b-a)**2/c2) for a,b in zip(x[:j],x[1:j+1]))
@lru_cache(maxsize=3)
def spectral(n):
    return [(q,hypot(mass,speed*q),w*q*q*profile(q))for q,w in leg(n,0,cut)]
@lru_cache(maxsize=40000)
def wave(t,x,n):
    u=ut=ux=utt=uxx0=0j
    for q,m,b in spectral(n):
        a=q*x
        if abs(a)<1.e-3:
            r=1+a*a*(-1/6+a*a*(1/120-a*a/5040))
            s=a*(-1/3+a*a*(1/30-a*a/840))
        else:r=sin(a)/a;s=(cos(a)-r)/a
        z=b*exp(-1j*m*t)
        p=z*r;u+=p;ut-=1j*m*p;utt-=m*m*p;ux+=z*q*s;uxx0-=z*(q*q/3)
    return u,ut,ux,utt,uxx0
def info(t,n):
    u,ut,_,utt,k=wave(t,0.,n)
    g=ut/u;gp=utt/u-g*g
    m=-g.imag;h=g.real/m
    return u,m,h,(gp.real+h*gp.imag)/m,k/u
def inverse(t,y,n,hmode=False):
    for _ in range(10):
        u,m,h,d,_=info(t,n)
        e=(y-h)/d if hmode else -phase(y/u)/m
        t+=e
        if abs(e)<2.e-14:return t
    raise RuntimeError('calibration')
def expected(v,f,j,n):
    R=1/sqrt(1-v*v/c2)
    _,a,h,d,z=info(T[0]/R,n);_,p,_,_,k=info(T[j]/R,n)
    second=R*R*(z.imag*f[0]**2/a-k.imag*f[j]**2/p)+R**3/c2*fsum(10*(b-a)**2 for a,b in zip(f[:j],f[1:j+1]))
    bias=-R*v*(z.real+h*z.imag)/(a*d)*f[0]*(a/p-1)
    return second,bias
def ideal(v,f,eps,j,n):
    R=1/sqrt(1-v*v/c2)
    phase_ages=[]
    for i in (0,j):
        y=T[i]/R;d=R*eps*f[i]
        u,ut,ux,*_=wave(y-v*d/c2,d,n)
        a=inverse(y,u,n)
        if i==0:
            g=(ut-v*ux)/u
            b=inverse(y,-g.real/g.imag,n,True)
            offset=info(b,n)[0]/u
        else:b=inverse(y,u*offset,n)
        phase_ages.append((a,b))
    x=[v*t+eps*z for t,z in zip(T,f)]
    age=path_age(x,j)
    return tuple(y-x-age for x,y in zip(*phase_ages))
def predictions():
    results=[]
    for v in (.2,.35,.275,-.2):
        for key,f in F.items():
            for j in ends:
                second,bias=expected(v,f,j,96)
                second0,bias0=expected(v,f,j,48)
                z=dict(v=v,shape=key,j=j,second=second,bias=bias,quadrature=max(abs(second0-second),abs(bias0-bias)),limits=[])
                for e in (.001,.0005):
                    a,b=[ideal(v,f,s*e,j,96) for s in (1,-1)]
                    u=ideal(v,f,0.,j,96)
                    assert max(map(abs,u))<1e-12
                    sd=(a[0]+b[0]-2*u[0])/e**2
                    d=(a[0]-b[0])/(2*e)
                    hb=(a[1]-b[1])/(2*e)
                    z['limits'].append(dict(e=e,d=d,hb=hb,sd=sd,errors=[abs(d),abs(hb-bias),abs(sd-second)]))
                results.append(z)
    print('max quadrature discrepancy',max(x['quadrature']for x in results))
    for i in range(2):print('errors',i,[max(x['limits'][i]['errors'][k]for x in results)for k in range(3)])
    return results
def measured(c,d,ref,x,interp,check=False):
    k=c['h']
    u=[interp(d[j+294][0],p/k)for j,p in enumerate(x)]
    phase_steps=[phase(a/b)for a,b in zip(u,u[1:])]
    if min(phase_steps)<=0 or max(phase_steps)>=pi: return {}
    levels=[0.]
    for a in phase_steps:levels.append(levels[-1]+a)
    phi=ref['phase']
    start=phi[24]+remainder(-phase(u[0])-phi[24],tau)
    def ages(a):
        if a<phi[0]or a+levels[-1]>phi[-1]:return None
        result=[]
        for b in levels:
            j=max(1,bisect_left(phi,a+b))
            result.append(.1*(j-1+(a+b-phi[j-1])/(phi[j]-phi[j-1])))
        return [q-result[0]for q in result]
    age=ages(start)
    y=interp(d[294][1],x[0]/k)/u[0]
    s=cross(-y.real/y.imag,ref['H'])
    b=ages(linear(dict(enumerate(phi)),10*(s[0][0]-27))) if len(s)==1 else None
    return dict(lift=age,blind=b)
def differences(c,d,ref):
    out=[]
    v=c['velocity'];e=.02
    for key,f in F.items():
        vals=[]
        for delta in (0,e,-e):
            x=[v*t+delta*z for t,z in zip(T,f)]
            y=measured(c,d,ref,x,cubic)
            vals.append((x,y))
        for j in ends:
            second,bias=expected(v,f,j,96)
            z=dict(shape=key,j=j,ideal=[0.,bias,second])
            for mode in ('lift','blind'):
                if any(not record.get(mode)for _,record in vals):z[mode]=None;continue
                a,b,m=[record[mode][j]-path_age(x,j)for x,record in vals]
                z[mode]=dict(base=a,delta=(b-m)/(2*e),curvature=(b+m-2*a)/e**2)
            out.append(z)
    return out
def adversary(c,d,ref,rest):
    est=estimate('complex',c['h'],*d[294][:2])
    if 'fail'in est:return est
    x0=est['x'];v=est['v']
    def pos(b):return [x0+v*j/10+b*(1 if v>=0 else -1)*F['bend'][j]for j in range(100)]
    def legal(x):return max(map(abs,x))<=4 and max(abs(b-a) for a,b in zip(x,x[1:]))*10<speed
    def curve(x):
        z=measured(c,d,ref,x,linear).get('blind')
        if z==None:return None
        dt=[path_age(x,j)for j in range(100)]
        err=[a-b for a,b in zip(z,dt)]
        r=[(.1*j-z[j])/(.1*j-dt[j]) for j in range(1,100)]
        q=dict(endpoint=r[-1],accepted=sum(.95<=a<=1.05 for a in r),worst=max(map(abs,err))/dt[-1],clock=z[-1],
            proper=dt[-1],peak=max(map(abs,x)),vmax=max(abs(b-a)*10 for a,b in zip(x,x[1:])))
        q['pass_time']=.95<=r[-1]<=1.05 and q['worst']<.01
        if d[294][2]:
            marks=[]
            for j,p in enumerate(x):
                w=(1 if p>=0 else -1)*floor(abs(p)/c['h']+.5)
                marks.extend(d[294+j][2][w]+rest[294+j][2][0])
            q['floor']=min(marks)
            q['passes']=q['pass_time'] and min(marks)>.5
        return q
    if not legal(pos(0)):return dict(fail='initial path')
    q=curve(pos(0));record=dict(straight=q)
    if not q or q['clock']>=q['proper']:return record
    assert abs(evaluate(c,d,ref)['blind']['ratio']-q['endpoint'])<1e-10
    lo,hi=0.,1.5
    for _ in range(60):
        b=.5*(lo+hi)
        if legal(pos(b))and path_age(pos(b),99)>q['clock']:lo=b
        else:hi=b
    x=pos(lo)
    record.update(bend=lo,modified=curve(x))
    if record['modified']:record['residual']=record['modified']['proper']-q['clock']
    return record
def channel(c,d,i,x,method):
    h=c['h'];z=x/h
    def U(t):return cubic(d[t][0],z)
    u=U(i);j=floor(z)
    def derivative(s,f):
        return (f(-2)-8*f(-1)+8*f(1)-f(2))/(12*s)
    grad=cubic({n:derivative(h,lambda j:d[i][0][n+j])for n in range(j-1,j+3)},z)
    w=(cubic(d[i][1],z)if method=='canonical'else derivative(.1,lambda j:U(i+j)))
    return -(w/u).imag,-(grad/u).imag
def readings(c,d,ref,rest,bend,method):
    e=estimate('complex',c['h'],*d[294][:2])
    if 'fail'in e:return e
    x0=e['x'];v=e['v']
    b=bend if v>=0 else -bend
    positions=[x0+v*j/10+b*f for j,f in enumerate(F['bend'])]
    velocity=[v+pi*b/9.9*cos(pi*j/99)for j in range(100)]
    if max(map(abs,positions))>4:return dict(fail='aperture')
    m=measured(c,d,ref,positions,linear)
    if not m.get('blind'):return dict(fail='phase')
    guess=cross(H(x0,d[294],c['h']),ref['H'])
    assert len(guess)==1
    values={i:channel(c,rest,i,0.,method)[0]for i in range(272,419)}
    rows=[]
    for j,(x,w,a)in enumerate(zip(positions,velocity,m['blind'])):
        if abs(w)>=speed or not w:return dict(fail='velocity')
        age=guess[0][0]+a
        if age<27.2 or age>=41.8:return dict(fail='clock calibration')
        y=linear(values,age*10)
        ft,fx=channel(c,d,294+j,x,method)
        if ft<=0 or y<=0 or ft*ft<=c2*fx*fx:return dict(fail='covector')
        at,ax=ft/y,fx/y
        r=1/sqrt(1-w*w/c2)
        rows.append([(at-r)/(r-1),(c2*ax+r*w)/(r*w),(sqrt(at*at-c2*ax*ax)-1)/(r-1)])
    maxnorm=[max(map(abs,z))for z in zip(*rows)]
    scores=[sum(abs(x)<=.05 for x in z)for z in zip(*rows)]
    joint=sum(max(map(abs,z))<=.05 for z in rows)
    return dict(v=v,x=x0,bend=b,peak=maxnorm,acceptable=scores,all=joint,history=rows)
@lru_cache
def stencil(h):
    m=round(.2/h)
    points=[j*h for j in range(1,m+1)]
    a,b,c=[2*fsum(x**n for x in points)for n in (2,4,6)]
    weights=[(c*x-b*x**3)/(a*c-b*b)for x in points]
    assert abs(2*sum(x*w for x,w in zip(points,weights))-1)<1e-12
    assert abs(sum(x**3*w for x,w in zip(points,weights)))<1e-12
    return weights
def filtered(h,U,D):
    limit=round(3/h)
    grid=range(-limit,limit+1)
    w=stencil(h)
    G={i:sum(b*(U[i+j]-U[i-j])for j,b in enumerate(w,1))for i in grid}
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
def estimate_time(c,d,ref,smooth):
    scale=1.
    k=c['h'];s=filtered(k,*d[294][:2]) if smooth else estimate('complex',k,*d[294][:2])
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
    return dict(blind=blind,speed=v,position=z,h=h,fixed=infer(cal[24]))
class Channels(dict):
    def __init__(self,U,s,rng):
        self.U=U;self.s=s;self.rng=rng
    def __missing__(self,k):
        self[k]=self.U[k]+self.s*complex(self.rng.gauss(0,1),self.rng.gauss(0,1))
        return self[k]
def draw(d,level,rng,h):
    su,sd=[level*max(abs(x)for j,x in a.items() if abs(j*h)<=4.25)/sqrt(2)for a in d[294][:2]]
    noisy={j:(Channels(d[j][0],su,rng),None,None)for j in range(295,394)}
    noisy[294]=tuple({i:v+s*complex(rng.gauss(0,1),rng.gauss(0,1))for i,v in a.items()}for a,s in zip(d[294][:2],(su,sd)))+(None,)
    return noisy
def summary(rows,base):
    successful=[a for a in rows if a.get('blind')]
    error=sorted(abs(a['speed']-base)for a in rows if 'speed'in a)
    return dict(n=len(rows),admitted=len(successful),centers=len(error),time=sum(a['blind']['pass_time']for a in successful),
         all99=sum(a['blind']['pass_time'] and a['blind']['accepted']==99 for a in successful),
         fixed=sum(bool(a.get('fixed'))and a['fixed']['pass_time']for a in rows),
         absolute_speed=[error[ceil(q*len(error))-1]for q in (.5,.95)]if error else None)
def experiment(n,c,d,ref):
    h=c['h'];flat=evaluate(c,d,ref)
    assert flat['blind']==estimate_time(c,d,ref,False)['blind']
    correct=estimate_time(c,d,ref,True)
    gains=[sqrt(130)/(12*h),sqrt(2*sum(x*x for x in stencil(h)))]
    e=dict(gain=gains,primary=flat['blind'],smooth=correct['blind'],speed=flat['speed'],alt=correct['speed'],samples={})
    for lvl in [1e-7,1e-6,1e-5,1e-4,1e-3]:
        records=[[],[]];hist=[0]*4
        for j in range(256):
            seed=sha256(f'R209 noise {n}.{j}.{lvl}'.encode()).digest()
            z=draw(d,lvl,Random(seed),h)
            mask=0
            for k in range(2):
                result=estimate_time(c,z,ref,k)
                records[k].append(result)
                if result.get('blind') and result['blind']['accepted']==99 and result['blind']['pass_time']:mask+=1<<k
            hist[mask]+=1
        e['samples'][str(lvl)]=dict(results=[summary(a,flat['speed'])for a in records],paired_all=hist)
        print(n,lvl,[(z['time'],z['all99']) for z in e['samples'][str(lvl)]['results']],hist,flush=True)
    return e
def run(config,noise):
    out={};refs={}
    for name,c in config.items():
        free=c['d']==8
        d=row_data(c,name,free)
        if not c['velocity']:
            refs[c['d']]=prepare(c,d),d
        ref,rest=refs[c['d']]
        est,tr=extract(c,d,'complex',linear,not c['velocity'])
        assert tr
        if free:
            a=json.loads(Path(name+'.spheres').read_text())
            assert len(a)==100
            for t,w in a.items():tr[int(t)]['paths']['local'].update(w)
        if not c['velocity']:
            station=tr
            continue
        if noise:
            if c['d']==4 and c['gamma']:out[name]=experiment(name,c,d,ref)
            continue
        aligned=judge(c,station,tr,'local',True)
        aligned.pop('resultant')
        blind=evaluate(c,d,ref)
        assert blind['blind']
        gain_error=max(abs(evaluate(c,d,ref,k)['blind'][key]-blind['blind'][key])for k in (2j,-.4,exp(1.87j)*3.1)for key in ('ratio','relative','start'))
        fit=adversary(c,d,ref,rest)
        q=out[name]=dict(aligned=aligned,phase=blind,gain_error=gain_error,adversary=fit,
                     derivatives=differences(c,d,ref),covectors={})
        for method in ('canonical','difference'):
            q['covectors'][method]={}
            for which,b in (('line',0.),('bend',fit.get('bend'))):
                if b!=None:q['covectors'][method][which]=readings(c,d,ref,rest,b,method)
        print(name,'floor',aligned['floor'],'delay',blind['blind']['ratio'],'in band',blind['blind']['accepted'],'/99, local consistency',
             q['covectors']['canonical']['line'].get('all'),'/100, fitted endpoint',fit.get('modified',{}).get('endpoint'),
             'fitted relative count',fit.get('modified',{}).get('accepted'))
    return out
if __name__=='__main__':
    noise='noise'in sys.argv
    for row in Path('archive.sha256').read_text().splitlines():
        h,p=row.split();assert sha256(Path(p).read_bytes()).hexdigest()==h
    here=Path.cwd()
    raw=json.loads(gzip.decompress(Path('data.gz').read_bytes()))
    config=json.loads(Path('cases.json').read_text())
    res={}if noise else dict(ideal=predictions())
    with tempfile.TemporaryDirectory()as td:
        os.chdir(td)
        for p,t in raw.items():
            assert Path(p).name==p
            Path(p).write_text(t)
        res['measured']=run(config,noise)
        os.chdir(here)
    Path('noise.json'if noise else 'results.json').write_text(json.dumps(res,indent=1,allow_nan=False)+'\n')
