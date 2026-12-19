"""R784 .025 sensitivity. Use existing R641 matched-step poles."""
import forecast as F
from score import run
import numpy as np
labels=['test395_weak_1_0.025_0_0.02131','fast360_weak_1_0.025_0_0.02182','multi360_weak_1_0.025_0_0.01187','multi360_weak_1_0.025_0_0.012045','test395_weak_1_0.025_0_0.15994']
F.modes=[np.load('../../round641/native/'+s+'.npz') for s in labels]
F.V=np.stack([m['x'][6] for m in F.modes])
F.Z=np.array([m['z'] for m in F.modes])
F.g=F.Z.real;F.P=np.array([m['power'].sum() for m in F.modes])
assert np.allclose(np.linalg.norm(F.V,axis=1),1) and all(m['mode']==2 for m in F.modes)
print('Omega',F.Z.imag,'gamma',F.g,'power',F.P)
c=abs(np.array([m['coeff'][0] for m in F.modes]))
print('R641 W',c,*F.timing(c))
if __name__=='__main__':
 run('fine')
 a,_=F.load('fine')
 assert len(a)==20001
 for p,q in [(2000,20000),(2000,11000),(11000,20000)]:
    for d in [False,True]:
        coeff,cos,k=F.estimate(a,p,q,demod=d)
        print('fine',p,q,d,'%.2f'%k,*[' '.join('%.6g'%v for v in row) for row in (coeff,cos,*F.timing(coeff))])
