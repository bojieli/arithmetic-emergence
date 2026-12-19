from pathlib import Path
from statistics import fmean
from array import array
from math import pi,sqrt,fsum,isfinite
import sys,json

def rms(v):return sqrt(fmean(x*x for x in v))
C=1.01
B=(1+.25*.2**4)/12
sigma=1.6
Z=.999997108

def perturb(j,r):
    H=1/j-.6
    return Z*15*B*H/(2*C*r**3)*(1-7*sigma*sigma/(r*r))

def samples(low,order):
    for j in (1,2,3):
        h=.2*sqrt(j)
        for i in range(2,120):
            r=i*h
            if r<low-1e-9 or r>1.5*low+1e-9:continue
            w=[(-1,.5),(1,-.5)] if order==2 else [(-2,-1/12),(-1,2/3),(1,-2/3),(2,1/12)]
            ref=fsum(perturb(j,r+k*h)*v for k,v in w)*r*r/h
            yield [(122*(j-1)+i+k,v*4*pi*C*r*r/h) for k,v in w],ref

def process(N,idx,d):
    ans=[]
    for low in (8,16):
        for order in (4,2):
            x,ref=zip(*samples(low,order))
            def evaluate(row,offset):
                return [fsum(row[offset+pos]*v for pos,v in w)-1 for w in x]
            rows=[evaluate(d,366*t) for t in range(256)]
            avg=list(map(fmean,zip(*rows)))
            obs=dict(N=N,idx=idx,low=low,order=order,count=len(ref),mean_rms=rms(avg),
                worst=max(map(rms,rows)),temporal=rms(a-b for row in rows for a,b in zip(row,avg)),
                projection=fsum(a*b for a,b in zip(avg,ref))/fsum(v*v for v in ref),
                predicted_miss=rms(a-b*(1-idx/2) for a,b in zip(avg,ref)))
            if idx in (0,2):
                source=Path('control' if idx==0 else '.')/f'{N}.static'
                static=[float(line.split()[-1]) for line in source.read_text().splitlines()]
                target=evaluate(static,0)
                obs.update(static_rms=rms(target),static_miss=rms(a-b for a,b in zip(avg,target)))
            assert all(map(isfinite,obs.values()))
            if order==4:print(N,idx,low,*['%.6g'%obs.get(key,0) for key in ['mean_rms','projection','worst','temporal','static_rms','static_miss']])
            ans.append(obs)
    return ans

def run(N):
    B=366*1024
    ctrl=Path('control');ctrl.mkdir(exist_ok=True)
    base=Path('../../round82/shell')
    if (base/f'{N}.bin').exists():
        with open(base/f'{N}.bin','rb') as f:
            f.seek(B*6);v=f.read(B*2)
        (ctrl/f'{N}.late').write_bytes(v)
        (ctrl/f'{N}.static').write_bytes((base/f'{N}.static').read_bytes())
    runs=[tuple(map(int,line.split()[1:])) for line in Path(f'{N}.log').read_text().splitlines() if line.startswith('run ')]
    assert runs==[(N,j,2448) for j in (1,2,4)]
    with open(f'{N}.bin','rb') as f:
        for j in (0,1,2,4):
            if not j:raw=(ctrl/f'{N}.late').read_bytes()
            else:
                f.seek(6*B,1);raw=f.read(2*B)
            assert len(raw)==2*B
            d=array('d');d.frombytes(raw)
            if sys.byteorder!='little':d.byteswap()
            yield from process(N,j,d)
        assert not f.read()
if __name__=='__main__':
    sizes=list(map(int,sys.argv[1:])) or [400,600,800,1000]
    results=[x for n in sizes for x in run(n)]
    if len(sys.argv)==1:Path('results.json').write_text(json.dumps(results,indent=1)+'\n')
