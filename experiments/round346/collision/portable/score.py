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
    assert all(len(z)==48 for z in rows)
    m=d*5*L;b=memoryview(gzip.decompress(Path(n+'.gz').read_bytes())).cast('d')
    assert len(b)==86*m*2
    return rows,b
def track(bins,rows,t,m,h):
    x=rows[t][10]/h;j=floor(x);u=x-j
    def val(i):
        k=2*(m*(t-100)+i%m)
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
    p=calibrate(signal);idx=20 # registration starts at t10, rest series starts t8
    def lookup(value):
        assert 0<=value<=reference[-1]
        j=max(1,bisect_left(reference,value))
        return .1*(j-1-idx+(value-reference[j-1])/(reference[j]-reference[j-1]))
    return [.1*i-lookup(value+reference[idx])for i,value in enumerate(p)]
def span(a):return [min(a),max(a)]
def measure(n,d,L,name):
    first=read(n,d,L);second=read(name,d,L)
    if isinstance(first,dict):return first
    if isinstance(second,dict):return dict(error='reference')
    rows,b=first;rest,b0=second;m=5*d*L;h=.2/d
    dt=.1
    ts=range(100,186);x=[rows[t][10] for t in ts]
    vs=[(v-u)/dt for v,u in zip(x[1:],x)]
    ref=calibrate([complex(*z[18:20])for z in rest[80:201]])
    clock=[];line=[];overlap=[]
    for t in ts:
        u=track(b,rows,t,m,h);v=track(b0,rest,t,m,h)
        w=sum(y.conjugate()*z for y,z in zip(v,u))
        overlap.append(abs(w)/sqrt(fsum(abs(a)**2 for a in u)*fsum(abs(a)**2 for a in v)))
        clock.append(u[0]);line.append(w*v[0])
    age=[0.]
    for vel in vs:age.append(age[-1]+dt*(vel**2/c2)/(1+sqrt(1-vel**2/c2)))
    primary=invert(ref,clock);projection=invert(ref,line)
    low=min(z[k]for t in ts for k in (32,33)for z in (rows[t],rest[t]))
    resultant=min(rows[t][12]for t in ts)
    def score(obs):
        ratio=obs[-1]/age[-1]if age[-1]>1.e-14 else None
        rms=lambda z:sqrt(fmean(w*w for w in z))
        return dict(final=obs[-1],ratio=ratio,scale=span(obs),rms0=rms(obs),rms=rms([u-v for u,v in zip(obs,age)]),
           accepted=sum(.95*w<=y<=1.05*w for w,y in zip(age[1:],obs[1:])),endpoint=bool(age[-1]>=1.e-7 and .95<=ratio<=1.05))
    z=score(primary)
    return dict(shift=x[-1]-x[0],x0=x[0],x1=x[-1],mean=fmean(vs),v=span(vs),first=fmean(vs[:10]),last=fmean(vs[-10:]),initial=rows[0][10],final=rows[-1][10],
       charge=max(abs(a[1]/rows[0][1]-1)for a in rows),resultant=resultant,peak=max(t[8]for t in rows)/d,negative=max(t[3]/t[1]for t in rows),pulse=max(t[9]for t in rows),
       low=low,overlap=min(overlap),phase0=phase(clock[0]/complex(*rest[100][18:20])),expected=age[-1],primary=z,projection=score(projection),
       passed=bool(z['endpoint']and min(overlap)>.95 and low>.5 and resultant>.1),trace=dict(x=x,v=vs,overlap=overlap,metric=age,primary=primary,projection=projection))
def run():
    data={}
    for p in sorted(Path().glob('d*L*g*a*.gz')):
        n=p.stem;d,L,g,A,direction=re.fullmatch(r'd(\d+)L(\d+)g(\d+)a(\d+)(p|n)',n).groups()
        f=f'd{d}L{L}g{g}a0p'
        if f not in records:continue
        q=data[n]=measure(n,int(d),int(L),f)
        if 'error'in q:print(n,q);continue
        print(n,*(f'{i:.7g}' for i in (q['mean'],q['expected'],q['primary']['final'],q['projection']['final'],q['low'],q['overlap'])),q['passed'])
    for n,q in data.items():
        if n.endswith('n')and n[:-1]+'p'in data:
            p=data[n[:-1]+'p']
            if 'error'in q or 'error'in p:continue
            q['reversal']=dict(x=max(abs(u+v)for u,v in zip(q['trace']['x'],p['trace']['x'])),
                 phase=max(abs(u-v)for u,v in zip(q['trace']['primary'],p['trace']['primary'])))
    Path('results.json').write_text(json.dumps(data,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':run()
