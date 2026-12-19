import gzip,hashlib,json
from pathlib import Path
from math import *
from cmath import phase
from bisect import bisect_left
K0=.20890894205034952
C=12*(1+K0)
A=84.79318771573914;B=35.209983648649875
r=1+.04*(.2*log(A)-.8)
z=((1+1/r)/2)**2*(1+r*r)/2
c2=z*(1+K0);speed=sqrt(c2);mass=sqrt(z*K0*(5-sqrt(5))/2)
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
def raw_pair(dot,x,h):
    U,D,_=dot
    z=x/h;j=floor(z)
    u=linear(U,z)
    d=linear(D,z)/u
    G={i:(U[i-2]-8*U[i-1]+8*U[i+1]-U[i+2])/(12*h) for i in (j,j+1)}
    g=linear(G,z)/u
    if d.imag>=0 or d.imag*d.imag<=c2*g.imag*g.imag:return None
    return -d.real/d.imag,sqrt(d.imag*d.imag-c2*g.imag*g.imag),u
def library(d,h):
    values=[raw_pair(dot,0.,h)for dot in d]
    assert all(x!=None for x in values)
    F=[0.]
    for x,y in zip(values,values[1:]):
        inc=phase(x[2]/y[2])
        assert 0<inc<pi
        F.append(F[-1]+inc)
    return dict(H=[x[0]for x in values],W=[x[1]for x in values],F=F)
def bracket(pair,ref):
    ht,w,_=pair
    roots=[]
    for i,(a,b)in enumerate(zip(ref['H'],ref['H'][1:])):
        if min(a,b)-1e-13<=ht<=max(a,b)+1e-13:
            if abs(a-b)<1.e-14:return []
            t=(ht-a)/(b-a)
            k=i+t
            if roots and abs(k-roots[-1][1])<1.e-7:continue
            freq=ref['W'][i]*(1-t)+ref['W'][i+1]*t
            p=ref['F'][i]*(1-t)+ref['F'][i+1]*t
            roots.append((abs(freq-w),k,p))
    return sorted(roots)
def diagnose(record,ref,h):
    # record is a sequence of unlabeled apertures. No starting age or speed.
    first=record[0]
    est=estimate('complex',h,*first[:2])
    result=dict(estimate=est)
    def fail(s):
        result.update(error=s)
        return result
    if 'fail'in est:return fail('center')
    x=est['x'];v=est['v']
    pair=raw_pair(first,x,h)
    if not pair:return fail('not timelike')
    candidates=bracket(pair,ref)
    result.update(candidates=candidates,H=pair[0],W=pair[1])
    if not candidates:return fail('missing')
    if len(candidates)>1 and candidates[1][0]-candidates[0][0]<1.e-10:return fail('tie')
    e,k,p=candidates[0]
    result['start']=k*.1
    F=ref['F']
    times=[]
    prev=None
    for i,d in enumerate(record):
        xi=x+v*i*.1
        if abs(xi)>4:return fail('aperture')
        u=linear(d[0],xi/h)
        if i>0:
            inc=phase(prev/u)
            if not (0<inc<pi):return fail('phase')
            p+=inc
        prev=u
        if p<0 or p>F[-1]:return fail('outside')
        j=max(1,bisect_left(F,p))
        times.append(.1*(j-1+(p-F[j-1])/(F[j]-F[j-1])-k))
    if abs(v)<1.e-10:return fail('stationary')
    factor=sqrt(1-v*v/c2)
    err=max(abs(z-i*.1*factor)for i,z in enumerate(times))/(.1*(len(times)-1)*factor)
    delay=[(i*.1-t)/(i*.1*(1-factor))for i,t in enumerate(times)if i]
    good=err<.01 and .95<=delay[-1]<=1.05
    result.update(relative=err,ratio=delay[-1],accepted=sum(.95<=q<=1.05 for q in delay),duration=len(delay),timing=good,H_only=good and len(candidates)==1)
    return result
def library_at(d,h,x):
    samples=[raw_pair(d[t],x,h)for t in range(270,421)]
    if any(z==None for z in samples):return None
    ph=[0.]
    for a,b in zip(samples,samples[1:]):
        step=phase(a[2]/b[2])
        if not 0<step<pi:return None
        ph.append(ph[-1]+step)
    return dict(H=[q[0]for q in samples],W=[q[1]for q in samples],F=ph)
def reference(d,h,tile):
    e=estimate('complex',h,*d[294][:2])
    if 'fail'in e:return None,dict(fail=e['fail'])
    x=e['x']
    ref=library_at(d,h,x)
    floor0=min(min(fractions(tile,h,t,x))for t in range(294,394))
    return ref,dict(x=x,v=e['v'],classified_moving=abs(e['v'])>=1e-7,valid=bool(ref),floor=floor0)
def test_channel(h,d,cal,refweights,w,amp):
    if not cal:return dict(error='calibration')
    first=estimate('complex',h,*d[294][:2])
    if 'fail'in first:return dict(error=first['fail'])
    if abs(first['v'])<1e-7:return dict(error='stationary')
    out=diagnose([d[t]for t in range(294,394)],cal,h)
    p=out['estimate']
    if 'error'in out or abs(p['v'])<1e-7:
        out['error']=out.get('error','stationary');return out
    floor_m=min(min(fractions(w,h,t,p['x']+p['v']*(t-294)/10))for t in range(294,394))
    low=min(floor_m,refweights['floor'])
    return dict(x=p['x'],v=p['v'],age=out['start'],ratio=out['ratio'],relative=out['relative'],accepted=out['accepted'],
             floor=low,moving=floor_m,timing=out['timing'],joint=out['timing']and low>.5,usable=out['timing']and low>.5 and amp>=.1)
def location(h,data):
    e=estimate('complex',h,*data[294][:2])
    if 'fail'in e or abs(e['v'])<1.e-7:return None
    return e
def choose_group(d,h,libs):
    e=location(h,d)
    if not e:return []
    pair=raw_pair(d[294],e['x'],h)
    if not pair:return []
    options=[]
    for key,cal in libs.items():
        if cal:
            for err,pos,ph in bracket(pair,cal):
                options.append((err,key,pos*.1))
    return sorted(options)
def choose(options):
    if not options or len(options)>1 and options[1][0]-options[0][0]<=1e-10:return None
    return options[0][1]
def load_channel(row,h):
    U,D,samples=row['U'],row['D'],row['samples']
    radial=row['r']
    def decode(values,first):
        return {first+j:complex(z[0],z[1])for j,z in enumerate(values)}
    pilot=(decode(U,-radial),decode(D,-radial),None)
    d={294:pilot}
    for key,values in samples.items():
        j=int(key)
        xi,u,v=values
        if j!=294:d[j]=decode(u,xi),decode(v,xi),None
    return d
def fractions(weights,h,t,z):
    n=(1 if z>=0 else -1)*floor(abs(z)/h+.5)
    idx,a,b=weights[str(t)]
    assert n==idx
    return a,b
def select(rows,h):
    power=[]
    for ch in rows:
        U=ch[294][0]
        power.append(sum(q*q for i in range(-round(3/h),round(3/h)+1) for q in (U[i].real,U[i].imag)))
    s=max(range(5),key=power.__getitem__)
    return s,[sqrt(y/power[s])for y in power]
def verify(raw):
    h=raw['h']
    refs={};quality={};results={}
    for key,channels in raw['stationary'].items():
        waves=[load_channel(q,h)for q in channels]
        chosen,power=select(waves,h)
        assert chosen==0
        refs[key],quality[key]=reference(waves[chosen],h,channels[chosen]['weights'])
    for n,rows in raw['records'].items():
        result=results[n]=dict(profile=n[0],case=n[1:],controls={})
        for pose,channels in rows.items():
            waves=[load_channel(q,h)for q in channels]
            chosen,power=select(waves,h)
            u=waves[chosen]
            candidates=choose_group(u,h,refs)
            best=choose(candidates)
            without=choose([q for q in candidates if q[1]!=n[0]])
            scores={k:test_channel(h,u,ref,quality[n[0]],channels[chosen]['weights'],power[chosen]) for k,ref in refs.items()}
            result['controls'][pose]=dict(selected=chosen,target=raw['targets'][pose],chosen=best,without_matched=without,candidates=candidates,scores=scores)
        z=result['controls']['origin']
        print(n,'selected',z['chosen'],'without matched',z['without_matched'],'joint verdicts',{k:q.get('joint',False) for k,q in z['scores'].items()})
    return results
if __name__=='__main__':
    for line in Path('archive.sha256').read_text().splitlines():
        h,p=line.split()
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
    raw=json.loads(gzip.decompress(Path('samples.gz').read_bytes()))
    Path('results.json').write_text(json.dumps(verify(raw),allow_nan=False,indent=1)+'\n')
