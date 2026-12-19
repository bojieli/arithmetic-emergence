from phasecheck import *
from math import fsum
from functools import lru_cache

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
def check_set(label):
    direct=label in ('active','direct')
    groups=([jobs(j)for j in range(4)]if label=='direct' else [small(4)]if label=='active' else [small(d)for d in (2,4,8)]+[jobs(4)])
    out={};refs={}
    for cases in groups:
        for name,c in cases.items():
            if not direct and c['gamma']:continue
            if direct and not Path(name+'.txt').exists():continue
            d=row_data(c,name,not direct)
            if not c['velocity']:refs[name]=prepare(c,d),d;continue
            ref,rest=refs[f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"]
            a=out[name]={}
            a['delta']=differences(c,d,ref)
            if direct or c['period']==120:
                b=a['adversary']=adversary(c,d,ref,rest)
                print(name,b.get('straight',{}).get('endpoint'),b.get('bend'),b.get('modified'))
    return out
if __name__=='__main__':
    for arg in sys.argv[1:]:
        q=predictions()if arg=='ideal'else check_set(arg)
        Path('variation'+arg+'.json').write_text(json.dumps(q,indent=1,allow_nan=False)+'\n')
