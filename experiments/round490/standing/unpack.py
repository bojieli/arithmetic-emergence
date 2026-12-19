from pathlib import Path
import numpy as np
for f in Path('data').glob('*.npz'):
    y=np.load(f)['y']
    np.savetxt(f.with_suffix('.txt'),y,fmt='%.13g',header='time D100 Dall norm E50 E100 E200 z0 z1 z2 z3 z4 lo0 lo1 lo2 lo3 lo4 Re0 Im0 Re1 Im1 Re2 Im2 Re3 Im3 Re4 Im4')
