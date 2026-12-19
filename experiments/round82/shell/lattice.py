"""Post hoc continuum expansion of the residual shell error."""
from pathlib import Path
from math import pi,sqrt
from statistics import fmean
import json

def rms(v):return sqrt(fmean(a*a for a in v))
C=1.01
B=(1+.25*.2**4)/12
Z=.999997108
sigma=1.6

def estimate(j,r):
    H=1/j-.6
    return Z/r*(1+15*B*H/(2*C*r*r)*(1-7*sigma*sigma/(r*r)))

out=[]
for n in [400,500,600,800,1000]:
    field=[float(row.split()[-1]) for row in Path(f'{n}.static').read_text().splitlines()]
    for low in (8,16):
        rows=[]
        for j in [1,2,3]:
            h=.2*sqrt(j)
            for i in range(1,121):
                r=h*i;k=(j-1)*122+i
                if low-1e-9<=r<=1.5*low+1e-9:
                    exact=4*pi*C*r*r*(field[k-1]-field[k+1])/(2*h)-1
                    pred=r*r*(estimate(j,r-h)-estimate(j,r+h))/(2*h)-1
                    rows.append(dict(j=j,r=r,exact=exact,pred=pred))
        z=dict(N=n,low=low,exact=rms(x['exact'] for x in rows),residual=rms(x['exact']-x['pred'] for x in rows),rows=rows)
        print(n,low,z['exact'],z['residual'])
        out.append(z)
Path('lattice.json').write_text(json.dumps(out,indent=1)+'\n')
