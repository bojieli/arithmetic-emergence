from pathlib import Path
import json
from statistics import median
from math import hypot,remainder,isfinite,fsum,sqrt,atan2,pi
def read(name,partial=False):
    path=Path(name+'.txt')
    if partial and not path.exists():path=Path(name+'.part')
    c=json.loads(Path(name+'.json').read_text());data={};profiles={};stop=None
    for line in path.read_text().splitlines():
        fields=line.split()
        if fields[0]=='STOP':
            stop=int(fields[1]);continue
        row=list(map(float,fields[1:]))
        assert all(map(isfinite,row))
        t=int(row[0])
        if fields[0]=='D':assert len(row)==30;data[t]=row
        elif fields[0]=='P':
            assert len(row)==9
            arr=profiles.setdefault(t,[])
            assert len(arr)==row[1]
            arr.append(row[2:])
    if not partial:
        assert stop or max(data)==c['steps']
        assert all(len(v)==c['n'] for v in profiles.values())
    return c,data,profiles,stop
def radius(rows,center,c):
    n=c['n'];L=.2*n
    dist=[abs(remainder(.2*j-center,L)) for j in range(n)]
    weights=[v[0] for v in rows]
    d=sorted(zip(dist,weights));total=fsum(weights);s=0
    q={};cum={}
    for z,w in d:
        s+=w
        for k in (50,75,90,95,99):
            if s>=k*.01*total:q.setdefault(k,z)
    for r in (5,9.5,19,38,57,76,95,114):
        if r<L/2:cum[r]=sum(w for z,w in d if z<=r+1e-10)/total
    return dict(quantiles=q,mass_by_radius=cum,peak_over_initial=None)
def moments(name,partial=False):
    c,data,profiles,stop=read(name,partial)
    init=data[0];L=.2*c['n'];curve={};x=0
    for t,v in data.items():
        x+=remainder(v[1]-x,L)
        I=v[8];A0=init[10];volume=c['m']**2*c['n']
        b=[complex(v[18+2*d],v[19+2*d])/A0 for d in range(3)]
        b0=[complex(init[18+2*d],init[19+2*d])/A0 for d in range(3)]
        curve[t]=dict(tick=t,x=x,wrapped=v[1],resultant=v[2]/I,core=v[3]/A0,inner=v[7]/A0,
              action=v[10]/A0,intensity=I/init[8],core_intensity=v[4]/I,inner_intensity=v[6]/I,
              radial=sqrt((v[9]/I)/(init[9]/init[8])),axial=sqrt((v[5]/I)/(init[5]/init[8])),
              mu=v[12]/volume,mu_rms=sqrt(v[13]/volume),mu_peak=v[29],peak=v[28],
              broadening=(I**2/v[17])/(init[8]**2/init[17]),centroid_b=v[15]/I,centroid_c=v[16]/I,
              radial_b=sqrt(v[26]/I),radial_c=sqrt(v[27]/I),leak=[abs(y-z) for y,z in zip(b,b0)],
              moment=[[z.real,z.imag] for z in b],relative_phase=[atan2((y*z.conjugate()).imag,(y*z.conjugate()).real) for y,z in zip(b,b0)])
    for j,v in profiles.items():
        if j not in curve:continue
        p=radius(v,curve[j]['wrapped'],c)
        p['peak_over_initial']=max(r[0] for r in v)/max(r[0] for r in profiles[0])
        curve[j]['axial_profile']=p
    return c,curve,stop
def speed(a,j,k):
    return (a[k]['x']-a[j]['x'])/(.2*(k-j))
def stats(a,tick,H):
    arr=[(speed(a,t-tick,t),t) for t in range(tick,H+1,tick)]
    if not arr:return None
    fast=max(arr,key=lambda z:abs(z[0]))
    return dict(median=median(v for v,j in arr),fastest=fast,lowest=min(arr),highest=max(arr),jumps=[item for item in arr if abs(item[0])>1.2],
          backward=sum(v*arr[0][0]<0 for v,j in arr),cadence=tick,samples=len(arr))
def report(c,a,stop):
    H=max(a);v=a[H]
    err=max(abs(x['action']-1) for x in a.values())
    leak=[max(x['leak'][d] for x in a.values()) for d in range(3)]
    prob=min(x['resultant'] for x in a.values())
    q=dict(config=c,last=H,bound_crossed=stop,action_drift=err,max_leak=leak,peak=max(x['peak'] for x in a.values()),
           min_resultant=prob,reliable=prob>=.2,velocity8=stats(a,8,H),velocity40=stats(a,40,H),end=v,
           max_transverse_shift=max(hypot(x['centroid_b'],x['centroid_c']) for x in a.values()),
           snapshots={j:z for j,z in a.items() if 'axial_profile' in z or j==H})
    if H>=400:
        q.update(speed400=speed(a,0,400),initial_agreement=abs(speed(a,0,400)/c['speed']-1)<.05)
    if H>=1600:q.update(leak1600=[max(z['leak'][d] for j,z in a.items() if j<=1600) for d in range(3)])
    if H>=7232:
        late=speed(a,5424,7232);last=min(a[j]['core'] for j in a if 5424<=j<=7232)
        q.update(speed_late=late,min_core_late=last,passes=last>=.75 and a[7232]['radial']<=1.6 and a[7232]['axial']<=2.6 and prob>=.2 and abs(late/c['speed']-1)<=.10)
    return q
def compare(a,b,t):
    x,y=a[t],b[t]
    w=dict(core=x['core']-y['core'],radial=x['radial']/y['radial']-1,axial=x['axial']/y['axial']-1,center=x['x']-y['x'])
    w['passes']=max(abs(w[k]) for k in ('core','radial','axial'))<.05
    return w
def evaluate(names):
    data={};runs={}
    for name in names:
        c,a,stop=moments(name)
        data[name]=a;runs[name]=report(c,a,stop)
    for name,r in runs.items():
        a=data[name]
        for key,b in [('zero',name[:-1]+'0'),('smaller',name.replace('p2','p1',1))]:
            if b!=name and b in data:
                r[key]={j:compare(a,data[b],j) for j in (400,1600,7232) if j in a and j in data[b]}
    return runs
def brief(data):
    for name,r in data.items():
        z=r['end']
        print(name,r['last'],*(round(y,6) for y in [z['core'],z['radial'],z['axial'],r['min_resultant'],r['speed400'],r['velocity8']['fastest'][0]]),f"{max(r['max_leak']):.3g}",f"{r['action_drift']:.3g}")
