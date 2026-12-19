"""Exact phase combiner, deterministic rectangular grid and certified angular interpolation."""
from pathlib import Path
import math,json
n=384
s=[math.sin(math.tau*i/n) for i in range(n)]
peak=max(abs(x+y-s[(i+j)%n]) for i,x in enumerate(s) for j,y in enumerate(s))
assert abs(peak-3*math.sqrt(3)/2)<1e-11
rows=[]
for k in [.0001,.001,.01,.1,.2,.4,.6,.8,1]:
    gap=.5*math.sin(k*peak/2)**2
    lower=math.sin(k/2)**2/32
    assert lower<=gap<=9*k*k/8
    rows.append(dict(distortion=k,guaranteed_loss=lower,combiner_loss=gap,ratio=gap/k**2))
Path('distortion.json').write_text(json.dumps(dict(grid=n,peak=peak,checks=rows),indent=2)+'\n')
