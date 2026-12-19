from run import inspect
import json,sys,numpy as np
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
from pathlib import Path
from collections import defaultdict
import datetime
print("Snapshot UTC",datetime.datetime.now(datetime.timezone.utc))
def record(p):
    x=json.loads(p.read_text())
    assert x['name']==p.stem
    x['name']=str(p.with_suffix(''))
    return inspect(x)
def evaluate(b,br,z,zz):
    T=z['T']
    t=np.arange(T+1)
    m=t>=T/2
    rate=lambda y:np.polyfit(t[m],np.asarray(y)[m],1)[0]
    rat=rate(zz['phase'])/rate(br['phase'])
    v=rate(zz['W'])
    values=[]
    for frame in ['W','coreW','Wenergy']:
        for width in [15,31,61]:
            w=savgol_filter(zz[frame],width,2)
            dw=np.diff(w)
            if max(abs(dw))>=1:
                values.append(float('nan'))
                continue
            tau=np.r_[0,np.cumsum(np.sqrt(1-dw**2))]
            pred=rate(CubicSpline(t,br['phase'])(tau))/rate(br['phase'])
            values.append(rat-pred)
    return v,rat,values
def compact(z):
    margin=z['N']/2-16-z['args'][10]-2*z['R']-abs(z['end'])
    return z['core']>.8 and z['width_ratio']<1.5 and min(margin,z['damping_margin'])>0
archive={}
for arg in sys.argv[1:]:
    path=Path(arg)
    if not path.is_dir(): continue
    for p in sorted(path.glob('t*.json')):
        if not p.stat().st_size:continue
        r,a,dt,u,j=p.stem.split('_')
        if u=='0':continue
        x=json.loads(p.read_text())
        key=x['N'],x['T'],x['R'],int(dt),int(u),r,int(a)
        if key not in archive or int(j)>archive[key][0]:
            archive[key]=(int(j),p)
groups=defaultdict(dict)
print("N T R dt target species amp iteration status v phaseRatio historyResidual min9 max9 core width restCore restWidth restCompact margin loss balance pointRatio demodRatio speedDrift rateResidual")
for key,(j,p) in sorted(archive.items()):
    N,T,R,dt,u,r,a=key
    z,zz=record(p)
    b,br=record(p.parent/f'{r}_{a}_{dt}_0_0.json')
    assert z['args'][:12]==b['args'][:12] and z['target']==u/100
    v,rat,values=evaluate(b,br,z,zz)
    if N==440 and r=='t1' and a==12 and dt==125:
        assert abs(values[1]-{22:.00295134,31:.00398827}[u])<5e-9
    matched=abs(v-u/100)<2e-5
    status=('pass' if compact(z) else 'diffuse') if matched else ('failed' if j==5 else 'pending')
    print(*key,j,status,*[f'{val:.9g}' for val in (v,rat,values[1],min(values),max(values),z['core'],z['width_ratio'],b['core'],b['width_ratio'],int(compact(b)),z['damping_margin'],z['loss'],z['balance'],z['late']['point']/b['late']['point'],z['late']['demod']/b['late']['demod'],v-z['first']['W'],rat-np.sqrt(1-v*v))])
    if matched:
        groups[key[:5]][r,a]=(rat,compact(z),compact(b))
for group,rows in sorted(groups.items()):
    for a in (12,10,11,9):
        if ('t1',a) in rows and ('t2',a) in rows:
            x,y=rows['t1',a],rows['t2',a]
            print('species spread',*group,a,abs(x[0]-y[0]),'both movers compact',x[1] and y[1],'both rests compact',x[2] and y[2])
    for r in ('t1','t2'):
        if (r,12) in rows and (r,10) in rows:
            x,y=rows[r,12],rows[r,10]
            print('amp spread',*group,r,abs(x[0]-y[0]),'both movers compact',x[1] and y[1],'both rests compact',x[2] and y[2])
    if group[0]==700:
        control=(540,*group[1:])
        for k in rows.keys() & groups.get(control,{}).keys():
            delta=abs(rows[k][0]-groups[control][k][0])
            print('box',*group,*k,delta,'sensitive',delta>.0001)
print('Matched trajectories by time. N T R dt target species amp kind tick coreProxy allProxy harmonicProxy coreEnergy totalLoss RMSratio')
for key,(j,p) in sorted(archive.items()):
    z,zz=record(p)
    if abs(z['late']['W']-z['target'])>=2e-5:continue
    N,T,R,dt,u,r,a=key
    for typ,src in [('rest',p.parent/f'{r}_{a}_{dt}_0_0.json'),('move',p)]:
        x,xs=record(src)
        d=np.loadtxt(src.with_suffix('.dat'))
        for t in sorted({0,T//2,min(246,T),3*T//4,T}):
            print(*key,typ,t,*[f'{v:.7f}' for v in (xs['core'][t],d[t,31]/d[0,31],d[t,32]/d[0,31],d[t,68]/d[0,11],xs['loss'][t],xs['rms'][t]/xs['rms'][0])])
