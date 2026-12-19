"""Exploratory readout after locking the primary results. Two neighboring frames form a quadrature."""
from run import *
import cmath
def transform(r):
    y=[q[9]*cmath.exp(1j*q[8]) for q in r]
    series=[]
    for k in range(1,len(y)-1):
        z=.5*(y[k]+(y[k+1]-y[k-1])/(2j*math.sin(1.3)))
        series.append(r[k][:8]+[cmath.phase(z),abs(z)])
    # retain absolute indices, leave t=0 unused
    return [None]+series
out=[]
screen=read('screen')
for stage in ('screen','validation'):
    data=read(stage)
    d={k:transform(r) for k,r in data.items()}
    for (g,axis,v,e),r in d.items():
        if v==0 or e!=.003:continue
        m,b=fit(phase(transform(screen[g,axis,v,.01])[1:60],8))
        samples=[measure(d[g,axis,v,s*.003],d[g,0,0,s*.003],axis,v,s,(m,b-m)) for s in (1,-1)]
        gates=[all(a[k] for a in samples) for k in ('transport','binary','clock')]
        row=dict(stage=stage,g=g,axis=axis,v=v,gates=gates,samples=samples)
        out.append(row)
        if stage=='validation':print(g,axis,v,gates,round(samples[0]['correct'],4),round(samples[0]['maxstep'],4))
Path('detector.json').write_text(json.dumps(out,indent=2)+'\n')
