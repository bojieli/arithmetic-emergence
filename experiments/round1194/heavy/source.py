from pathlib import Path
def check(a,b,needle,change):
    src=Path(a).read_bytes()
    assert src.count(needle)==1
    assert src.replace(needle,change)==Path(b).read_bytes()
    print(a,b,'verified one change',needle,change)
check('../../round1185/heavy/overtone.cu','overtone.cu',b'+v*z/wz2*c',b'')
check('../../round1140/wide/energy.py','energy1194.py',b'v * z / axial**2 - 1j * omega',b'-1j * omega')
assert Path('plan').read_bytes()==Path('../../round1185/heavy/plan').read_bytes()
from energy1194 import energy
import numpy as np
E=energy(1/np.sqrt(5),h=2/3)
old=np.load('../../round1185/heavy/compact/heavy.npz')['total']
print('predicted E',E,'prior E',old,'delta ppm',1e6*(E/old-1))
