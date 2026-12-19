"""Post hoc large-volume expansion of the periodic source bias."""
from pathlib import Path
from math import sqrt,pi
from statistics import fmean
import json

def rms(x):
    return sqrt(fmean(e*e for e in x))

def data(n):
    return [float(s.split()[-1]) for s in Path(f'{n}.static').read_text().splitlines()]

def extract(field,low):
    for j in [1,2,3]:
        h=.2*sqrt(j)
        for i in range(1,121):
            r=h*i
            if low-1e-9<=r<=1.5*low+1e-9:
                k=122*(j-1)+i
                yield r,(field[k-1]-field[k+1])*(4*pi*1.01*r*r/(2*h))-1

results=[]
for low in (8,16):
    ref=[y for r,y in extract(data(1000),low)]
    for n in (400,500,600,800,1000):
        points=list(extract(data(n),low))
        e=[y for r,y in points]
        p=[-4*pi/3*(r/(.2*n))**3 for r,y in points]
        diff=[a-b for a,b in zip(e,ref)]
        diffp=[a*(1-(n/1000)**3) for a in p]
        out=dict(n=n,low=low,static=rms(e),leading=rms(p),residual=rms(a-b for a,b in zip(e,p)),shift=rms(diff),shift_residual=rms(a-b for a,b in zip(diff,diffp)))
        print(n,low,*['%.6g'%v for v in list(out.values())[2:]])
        results.append(out)
Path('images.json').write_text(json.dumps(results,indent=1)+'\n')
