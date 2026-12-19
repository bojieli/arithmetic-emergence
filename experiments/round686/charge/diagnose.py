import numpy as np
from pathlib import Path
print('file R energy sourceExcess endpoint stress residual predictedTimestep correctedResidualppm')
for fn in sorted(Path('.').glob('*.dat')):
 z=np.loadtxt(fn,skiprows=1)
 if len(z)!=15003:continue
 dt={'a':.25,'b':.125,'c':.0625}.get(fn.stem[-1],.25)
 for r in [80,120,160]:
    t,_,E,S,D,H,P,Q,J,A,U,L,low=z[z[:,1]==r].T
    avg=lambda x:np.trapezoid(x,t)/10000
    m=avg(E)
    endpoint=-(D[-1]-D[0])/(m*10000)
    excess=avg(S-E)/m
    stress=-avg(H)/m
    residual=excess-endpoint-stress
    approx=avg(L)*dt*dt/(8*m)
    print(fn,r,*np.round([m,excess,endpoint,stress,residual,approx,(residual-approx)*1e6],10))
