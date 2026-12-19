from array import array
from math import sqrt,pi,sin,cos,exp,fsum,hypot
from statistics import fmean
from pathlib import Path
import sys,json
import theory

def rms(e):
    return sqrt(fmean(v*v for v in e))

def gradient(d,low):
    samples=[]
    for j in [1,2,3]:
        h=.2*sqrt(j)
        for i in range(1,121):
            r=h*i
            if low-1e-9<=r<=1.5*low+1e-9:
                samples.append(((j-1)*122+i,4*pi*1.01*r*r/(2*h)))
    rows=[[(d[366*t+i-1]-d[366*t+i+1])*factor-1 for i,factor in samples] for t in range(256,512)]
    bias=list(map(fmean,zip(*rows)))
    return dict(worst=max(map(rms,rows)),temporal=rms(v-b for row in rows for v,b in zip(row,bias)),bias=rms(bias))

def source():
    f=[0.]*41
    for x in range(41):
        for y in range(41):
            for z in range(41):
                r2=.04*(x*x+y*y+z*z)
                if r2<=64:
                    f[x]+=exp(-r2/(2*1.6**2))*(1+(x>0))*(1+(y>0))*(1+(z>0))
    return f

def harmonic(mode,p):
    c=[cos(8*p*n) for n in range(len(mode))]
    s=[sin(8*p*n) for n in range(len(mode))]
    def dot(a,b):return fsum(x*y for x,y in zip(a,b))
    aa,bb,ab,ac,bc=dot(c,c),dot(s,s),dot(c,s),dot(c,mode),dot(s,mode)
    return hypot(ac*bb-bc*ab,bc*aa-ac*ab)/(aa*bb-ab*ab)

def run(N):
    runs=[tuple(map(int,line.split()[1:])) for line in Path(f'{N}.log').read_text().splitlines() if line.startswith('run ')]
    assert runs==[(N,w,r) for r in theory.schedule(N) for w in (0,1)]
    M=N//2+1
    f=source()
    with open(f'{N}.bin','rb') as file:
        for _,w,r in runs:
            d=array('d')
            d.fromfile(file,513*M+366*512)
            if sys.byteorder!='little':d.byteswap()
            grad=d[513*M:]
            modes=[]
            for k in (1,2,3):
                a=[cos(2*pi*k*i/N) for i in range(M)]
                s=fsum(v*ax for ax,v in zip(a,f))/sum(f)/(.2*N)**3
                scale=s*theory.static(N,k)
                weights=[v*(1 if i in (0,M-1) else 2)/N for i,v in enumerate(a)]
                measured=[fsum(val*wt for val,wt in zip(d[j*M:(j+1)*M],weights))/scale-1 for j in range(513)]
                predicted=theory.predict(N,k,r,w)
                p=theory.phase(N,k)
                amp=harmonic(measured,p)
                formula=theory.transmission(r*p,w)
                err=[x-y for x,y in zip(measured,predicted)]
                modes.append(dict(k=k,phase=p,static=scale,amp=amp,predicted_amp=harmonic(predicted,p),formula=formula,
                      amp_miss=abs(amp-formula),trajectory_miss=rms(err),maximum=max(map(abs,err))))
            near=gradient(grad,8);far=gradient(grad,16)
            print(N,w,r,*['%.6g'%modes[0][key] for key in ('amp','formula','trajectory_miss','amp_miss')],*['%.6g'%b[key] for b in (near,far) for key in ('worst','temporal')])
            yield dict(N=N,w=w,r=r,modes=modes,near=near,far=far)
        assert not file.read()

if __name__=='__main__':
    sizes=list(map(int,sys.argv[1:])) or [400,600,800,1000]
    results=[x for n in sizes for x in run(n)]
    if len(sys.argv)==1:Path('results.json').write_text(json.dumps(results,indent=1)+'\n')
