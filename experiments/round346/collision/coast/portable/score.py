import gzip,json,hashlib
from pathlib import Path
for line in Path('archive.sha256').read_text().splitlines():
    h,p=line.split()
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
records=json.loads(gzip.decompress(Path('trajectories.gz').read_bytes()))
from pathlib import Path
from math import *
from cmath import phase
import json,re,sys
from bisect import bisect_left
from statistics import fmean
r=1+.04*(.2*log(84.79318771573914)-.8)
c2=((1+1/r)/2)**2*(1+r*r)/2*(1+.20890894205034952)
def read(n,d,L):
    lines=records[n].splitlines()
    if len(lines)!=221 or not lines[-1].startswith('D '):return dict(error=lines[-1][:25])
    rows=[list(map(float,t.split()[2:])) for t in lines]
    assert all(len(z)==50 for z in rows)
    m=d*5*L;b=memoryview(gzip.decompress(Path(n+'.gz').read_bytes())).cast('d')
    assert len(b)==36*m*2
    return rows,b
def track(bins,rows,t,m,h):
    x=rows[t][10]/h;j=floor(x);u=x-j
    def val(i):
        k=2*(m*(t-150)+i%m)
        return complex(bins[k],bins[k+1])
    out=[(1-u)*val(j+i)+u*val(j+i+1)for i in range(m)]
    assert abs(out[0]-complex(*rows[t][18:20]))<1.e-10
    return out
def calibrate(signal):
    out=[0.]
    for a,b in zip(signal,signal[1:]):
        t=phase(a/b)
        if not 0<t<pi:raise ArithmeticError('phase')
        out.append(out[-1]+t)
    return out
def invert(reference,signal):
    p=calibrate(signal);idx=70 # registration starts at t10, rest series starts t8
    def lookup(value):
        assert 0<=value<=reference[-1]
        j=max(1,bisect_left(reference,value))
        return .1*(j-1-idx+(value-reference[j-1])/(reference[j]-reference[j-1]))
    return [.1*i-lookup(value+reference[idx])for i,value in enumerate(p)]
def span(a):return [min(a),max(a)]
def measure(n,d,L,name):
    first,second=read(n,d,L),read(name,d,L)
    if isinstance(first,dict):return first
    if isinstance(second,dict):return dict(error='reference')
    rows,b=first;rest,b0=second;m=5*d*L;h=.2/d
    ts=range(150,186)
    x=[rows[t][10] for t in ts];v=[(b-a)*10 for a,b in zip(x,x[1:])]
    mean=fmean(v)
    if abs(mean)>1e-12:drift=sqrt(fmean((z-mean)**2 for z in v))/abs(mean)
    else:drift=None
    reference=calibrate([complex(*z[18:20])for z in rest[80:201]])
    point=[];line=[];corr=[]
    for t in ts:
        u=track(b,rows,t,m,h);q=track(b0,rest,t,m,h)
        dot=sum(y.conjugate()*z for y,z in zip(q,u))
        corr.append(abs(dot)/sqrt(fsum(abs(a)**2 for a in u)*fsum(abs(a)**2 for a in q)))
        point.append(u[0]);line.append(dot*q[0])
    age=[0.]
    for vel in v:
        if vel*vel>=c2:return dict(error='spacelike')
        age.append(age[-1]+.1*(vel*vel/c2)/(1+sqrt(1-vel*vel/c2)))
    primary=invert(reference,point);projection=invert(reference,line)
    low=min(z[k]for t in ts for k in (32,33)for z in (rows[t],rest[t]))
    resultant=min(rows[t][12] for t in ts)
    N=rows[0][5]
    cross=max(r[48]for r in rows[:150])/N if N else 0.
    trace=[((sqrt(rows[t][48])+sqrt(rest[t][48]))**2/N if N else 0.)for t in range(221)]
    level=max(trace[t]for t in ts);amp=max(rows[t][49]for t in ts)
    leak=level<.01 and cross>.1
    steady=abs(mean)>1.e-5 and drift<.2
    resolved=age[-1]>=1.e-7
    prepared=low>.5 and min(corr)>.95 and resultant>.1
    a=score(primary,age);b=score(projection,age)
    return dict(low=low,resultant=resultant,overlap=min(corr),mean=mean,v=span(v),drift=drift,
         charge=max(abs(z[1]/rows[0][1]-1)for z in rows),peak=max(z[8]for z in rows)/d,
         contamination=level,cross=cross,neutral_max=amp,isolated=leak,steady=steady,resolved=resolved,prepared=prepared,
         expected=age[-1],primary=a,projection=b,passed=leak and steady and resolved and prepared and a['endpoint'] and b['endpoint'],
         trace=dict(x=x,v=v,overlap=corr,metric=age,primary=primary,projection=projection,leak=trace))
def score(obs,age):
    ratio=obs[-1]/age[-1] if age[-1]>1.e-14 else None
    return dict(final=obs[-1],ratio=ratio,scale=span(obs),accepted=sum(.95*w<=y<=1.05*w for w,y in zip(age[1:],obs[1:])),
        endpoint=bool(age[-1]>=1.e-7 and .95<=ratio<=1.05),
        rms0=sqrt(fmean(t*t for t in obs)),rms=sqrt(fmean((x-y)**2 for x,y in zip(obs,age))))
def combine(p,n):
    a,b=p['trace'],n['trace']
    together={key:[(x+y)/2 for x,y in zip(a[key],b[key])]for key in ('primary','projection','metric')}
    q=dict(expected=together['metric'][-1],trace=together)
    for key in ('primary','projection'):
        q[key]=score(together[key],together['metric'])
        q[key]['odd']=.5*(a[key][-1]-b[key][-1])
    q['both']=all(z['prepared']and z['resolved']and z['steady']and z['isolated']for z in (p,n))
    q['both_timing']=q['primary']['endpoint']and q['projection']['endpoint']
    return q
def run():
    data={};pairs={}
    for p in sorted(Path().glob('d*L*g*a*.gz')):
        n=p.stem
        d,L,g,A,direction,shape=re.fullmatch(r'd(\d+)L(\d+)g(\d+)a(\d+)(p|n)(1|2)',n).groups()
        f=f'd{d}L{L}g{g}a0p1'
        if f not in records:continue
        q=data[n]=measure(n,int(d),int(L),f)
        if 'error'in q:print(n,q);continue
        print(n,*(f'{i:.6g}' for i in (q['mean'],q['drift'] or 0,q['contamination'],q['expected'],q['primary']['final'],q['projection']['final'],q['low'],q['overlap'])),q['passed'])
    for n,z in data.items():
        if n[-2]!='p':continue
        k=n[:-2]+'n'+n[-1]
        if k not in data or 'error'in z or 'error'in data[k]:continue
        q=pairs[n]=combine(z,data[k])
        print('pair',n,q['expected'],q['primary']['ratio'],q['projection']['ratio'],q['both'],q['both_timing'])
    for f,q in (('results',data),('pairs',pairs)):
        Path(f+'.json').write_text(json.dumps(q,allow_nan=False,indent=1)+'\n')
if __name__=='__main__':run()
