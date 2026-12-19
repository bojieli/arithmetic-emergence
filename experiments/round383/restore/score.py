import numpy as np
from pathlib import Path
for p in sorted(Path('data').glob('*.dat')):
 q=np.loadtxt(p)
 assert q.shape==(421,82)
 E=q[:,11];F=q[:,1];Q=q[:,33];x=q[:,60]/q[:,31]
 width=np.sqrt(q[:,5]/F)
 print(p.stem,'E0 %.9f Ecore %.6f charge %.6g balance %.6g Q- %d Q+ %d Smin %.6f peakB %.6g'%(E[0],q[-1,68]/E[0],max(abs(Q/Q[0]-1)),max(abs((E+q[:,12])/E[0]-1)),max(q[:,27]),max(q[:,28]),min(q[:,75]),max(q[:,32])/q[0,31]))
 if p.stem.endswith('_0') or p.stem.endswith('rest'):
    print('relative width min / end',min(width)/width[0],width[-1]/width[0])
