import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
base=Path('compact')
def inputs(motion):
    data=[]
    for reference,tilt in [('round1114/transfer','round1117/tilt'),('round1123/timestep','round1125/tilt')]:
        ref=Path('../../'+reference+'/compact/rest')
        moving=Path('../../'+(reference if motion=='axial' else tilt)+'/compact/'+motion)
        data.append(np.stack([a.wave(j)['phase'] for j in (ref,moving)]))
    return data
def matched(pair):
    x,z=pair
    return 1e6*(a.fit(z)/a.fit(np.interp(a.tau,a.t,x))-1)
def forecast(motion):
    c,f=inputs(motion)
    pair=(5*f-c)/4
    age=(5*a.inverse(*f)-a.inverse(*c))/4
    print(motion,'matched',matched(pair),'max phase',a.windows(a.inverse(*pair))[:4],'max age',a.windows(age)[:4])
    return pair,age
if __name__=='__main__':
    for name in ['axial','tilt3']:forecast(name)
