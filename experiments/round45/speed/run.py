"""Real nonlinear wave calibration. AXIAL contains measurements from round44/axial."""
AXIAL=[
(6, 287.6171977712987, 3600, 0.9166806611861634, 0.9166343592452706),
(4, 191.32119747850072, 2400, 0.9169706984142689, 0.9168685989715506),
(3, 143.0421706639557, 1800, 0.9173686287643993, 0.9173344876449322),
(2, 94.49821342685556, 1200, 0.9184311905207937, 0.9183871320190894),
(1, 44.757809413850524, 600, 0.9249537950066121, 0.924155078664359),
]
from math import log,sqrt,exp,cos,sin,tau,gcd
from pathlib import Path
import random,json,statistics

def advance(old,x,hop,dt):
    f=x[1:]+x[:1]
    return [2*z-old[j]+hop*(x[j-1]+f[j]-2*z)+dt**2*(.1*log(max(z*z,1e-100))-1)*z for j,z in enumerate(x)]

def modes(n,hop,dt,amplitude=1.):
    choices=[i for i in range(1,n//2) if gcd(i,n)==1]
    records=[]
    for f in [choices[0],choices[len(choices)//2],choices[-1]]:
        x=[amplitude*cos(tau*(f*j%n)/n) for j in range(n)]
        y=advance(x,x,hop,dt)
        records.append((4*sin(tau*f/(2*n))**2,x,y))
    return records

def estimate(records,sigma=0,rng=None):
    def ratio(x,y):
        if sigma:y=[v+rng.gauss(0,sigma) for v in y]
        return sum(a*(a-b) for a,b in zip(x,y))/sum(a*a for a in x)
    (k,a,b),(f,c,d),(g,e,h)=records
    p,q,r=ratio(a,b),ratio(c,d),ratio(e,h)
    slope=(r-p)/(g-k)
    return sqrt(max(0,slope)),abs(q-p-slope*(f-k))

def slope(points):
    x,y=map(statistics.mean,zip(*points))
    return sum((i-x)*(j-y) for i,j in points)/sum((i-x)**2 for i,j in points)
def pulse(axis,s,kind):
    # Lengthen X to avoid wrapping during the test. Neutral fields are uniform in all spectator coordinates.
    h=1/s if axis=='W' else 1.
    dt=.2/s
    n=121*s if axis=='W' else 120
    grid=[h*(j if j<=n//2 else j-n) for j in range(n)]
    k=1.45/sqrt(h)
    if kind=='impulse':
        x=[1.]+[0.]*(n-1)
    else:
        x=[exp(-.5*(l/4)**2)*cos(k*l) for l in grid]
    old=x[:]
    records=[]
    sensors=[round(l/h) for l in (10,15,20,25)]
    observed=[[] for _ in sensors]
    for step in range(35*5*s+1):
        for j,pos in enumerate(sensors):observed[j].append(x[pos])
        if step>=15*5*s and step%s==0:
            intensity=[v*v for v in x[1:n//2]]
            center=sum(j*v for j,v in enumerate(intensity,1))/sum(intensity)
            records.append((step,center))
        old,x=x,advance(old,x,(dt/h)**2,dt)
    data=dict(kind=kind,k=k if kind!='impulse' else None,sensors=sensors)
    if kind=='impulse':
        times=[]
        for a in observed:
            times.append([next((j for j,y in enumerate(a) if abs(y)>t),None) for t in (0,1e-10,1e-5,.001,.01)])
        data['ticks']=times
        data['estimated']=[1/slope(list(zip(sensors,v))) if None not in v else None for v in zip(*times)]
    else:
        data['speed']=slope(records)
    return data
def periods(hop,dt,amp):
    # Exact reduction on cycles divisible by four, using homogeneous, ++-- and +- profiles.
    points=[]
    for pattern in ([1]*4,[1,1,-1,-1],[1,-1,1,-1]):
        x=[a*amp for a in pattern]
        old=x[:]
        markers=[]
        for n in range(100000):
            y=advance(old,x,hop,dt)
            if x[0]*y[0]<0:markers.append(n+x[0]/(x[0]-y[0]))
            old,x=x,y
            if len(markers)>=16:break
        period=2*slope(list(enumerate(markers)))
        points.append(period)
    lambdas=[4*sin(tau/(2*t))**2 for t in points]
    return dict(periods=points,fit=sqrt((lambdas[-1]-lambdas[0])/4),
                middle=lambdas[1]-(lambdas[0]+lambdas[2])/2)

def main():
    rows=[]
    for s in [1,2,3,4,6,12]:
        for axis in ('W','X'):
            if s==12 and axis=='X':continue
            dt=.2/s
            h=1/s if axis=='W' else 1
            n=121*s if axis=='W' else 20
            records=modes(n,(dt/h)**2,dt)
            cal,err=estimate(records)
            assert abs(cal-dt/h)<1e-11 and err<1e-12
            rng=random.Random(6187)
            noisy=[estimate(records,.001,rng)[0] for _ in range(100)]
            peak=pulse(axis,s,'packet')
            impulse=pulse(axis,s,'impulse')
            assert s==12 or abs(impulse['estimated'][0]-1)<1e-12
            row=dict(s=s,axis=axis,estimated=cal,holdout_error=err,
                     ratio_to_true=cal*h/dt,
                     median_noise_error=statistics.median(abs(y/cal-1) for y in noisy),
                     clocks_independent=periods((dt/h)**2,dt,1.),
                     packet=peak,impulse=impulse,packet_ratio=peak['speed']/cal,
                     impulse_ratio=[p/cal if p else None for p in impulse['estimated']])
            rows.append(row)
    controls=[]
    for c in (.63,1.34):
        for a in (.3,1.2):
            nu=c*.15
            rec=modes(121,nu*nu,.15,a)
            fit,err=estimate(rec)
            assert abs(fit-nu)<1e-13
            controls.append(dict(c=c,amp=a,target=nu,fit=fit,holdout=err,period=periods(nu*nu,.15,a)['fit']))
    clocks=[]
    for s,sites,ticks,C,D in AXIAL:
        v=sites/ticks
        row=next(r for r in rows if r['axis']=='W' and r['s']==s)
        def rates(speed):
            x=v/speed
            if x>=1:return None
            P=sqrt(1-x*x)
            return dict(beta=x,P=P,carrier=C/P-1,tag=D/P-1)
        clocks.append(dict(s=s,measured_v=v,dispersion=rates(row['estimated']),
            periods=rates(row['clocks_independent']['fit']),front=rates(row['impulse']['estimated'][0]),
            packet=rates(row['packet']['speed'])))
    # Extrapolate pulse speeds using measured carrier phase per site, with no speed prior.
    trends=[]
    for series in ([2,3,4],[3,4,6],[4,6,12]):
        points=[((x['packet']['k']/x['s'])**2,x['packet']['speed']) for x in rows if x['axis']=='W' and x['s'] in series]
        b=slope(points)
        a=statistics.mean(y-b*x for x,y in points)
        trends.append(dict(series=series,intercept=a,slope=b))
    out=dict(rows=rows,controls=controls,clocks=clocks,propagation=trends)
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
