from echo import *
from pathlib import Path
import json
out={}
for L in (80,100,120):
    row={}
    for dual in (False,True):
        prob=1.
        for i in range(31):
            amp=M.sqrt(M.fsum(path(i,n*pi/12000,L,6,mag)**2 for mag in range(dual+1) for n in range(max(0,400*i-148),400*i+149)))
            prob*=M.erf(.5*amp/(M.sqrt(2)*.001))
        row['joint' if dual else 'electric']=prob
    out[L]=row
print(out)
Path('controls.json').write_text(json.dumps(out,indent=2)+'\n')
