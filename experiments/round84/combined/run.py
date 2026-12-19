from pathlib import Path
from statistics import fmean
from array import array
from math import pi,sqrt,fsum,isfinite,sin,cos,acos,log,prod
import sys,json

def rms(v):return sqrt(fmean(x*x for x in v))
C=1.01
Q=1.0004/(12+8/75)
W=.25+25*Q/9
A=1-37*Q/9
h=.19671567867310397

def phase(N):
    lam=4*W*sin(pi/N)**2+4*(A+4*Q)*sin(5*pi/N)**2
    U=84.7944954564049
    V=U*(1-h*h*(16-.2*log(U)))
    a,b,c,d=1.,0.,0.,1.
    for u in [U,V,-V,-U]:
        t=2-h*h*(lam+.8-.2*log(abs(u)))
        a,b,c,d=t*a-c,t*b-d,a,b
    return acos((a+d)/2)/4

def residual(t,p):
    if p==0:return abs(pi*pi*cos(t/2)/(pi*pi-t*t))
    return abs(2*sin(t/2)/t*prod((2*pi*j)**2/((2*pi*j)**2-t*t) for j in range(1,p+1)))

def samples(low,order):
    for j in (1,2,3):
        d=.2*sqrt(j)
        for i in range(2,120):
            r=i*d
            if r<low-1e-9 or r>1.5*low+1e-9:continue
            w=[(-1,.5),(1,-.5)] if order==2 else [(-2,-1/12),(-1,2/3),(1,-2/3),(2,1/12)]
            yield [(122*(j-1)+i+k,v*4*pi*C*r*r/d) for k,v in w]

def process(N,p,d,static):
    for low in (8,16):
        for order in (4,2):
            x=list(samples(low,order))
            def evaluate(row,offset):
                return [fsum(row[offset+pos]*v for pos,v in w)-1 for w in x]
            rows=[evaluate(d,366*t) for t in range(1024)]
            assert all(isfinite(v) for row in rows for v in row)
            late=rows[-256:]
            avg=list(map(fmean,zip(*late)))
            target=evaluate(static,0)
            obs=dict(N=N,p=p,low=low,order=order,count=len(x),mean_rms=rms(avg),
                worst=max(map(rms,late)),worst_hold=max(map(rms,rows)),
                maximum=max(abs(v) for row in late for v in row),
                temporal=rms(a-b for row in late for a,b in zip(row,avg)),
                static_rms=rms(target),static_miss=rms(a-b for a,b in zip(avg,target)),
                cycles=8192*phase(N)/(2*pi),residual=residual(8192*phase(N),p))
            assert all(map(isfinite,obs.values()))
            if order==4:print(N,p,low,*['%.6g'%obs[key] for key in ['mean_rms','worst','worst_hold','maximum','temporal','static_miss','residual']])
            yield obs

def run(N):
    B=366*1024
    logs=Path(f'{N}.log').read_text().splitlines()
    runs=[tuple(map(int,line.split()[1:])) for line in logs if line.startswith('run ')]
    assert runs==[(N,j,8192) for j in (5,1,0)]
    static=[float(line.split()[-1]) for line in Path(f'{N}.static').read_text().splitlines()]
    with open(f'{N}.bin','rb') as f:
        for p in (5,1,0):
            means=[float(line.split()[-1]) for line in logs if line.startswith(f'mean {p} ')]
            assert len(means)==512
            d=array('d');d.fromfile(f,B)
            if sys.byteorder!='little':d.byteswap()
            for z in process(N,p,d,static):
                z['mean_peak']=max(map(abs,means))
                yield z
        assert not f.read()

if __name__=='__main__':
    sizes=list(map(int,sys.argv[1:])) or [400,550,800,1000,1100]
    results=[x for n in sizes for x in run(n)]
    if len(sys.argv)==1:Path('results.json').write_text(json.dumps(results,indent=1)+'\n')
