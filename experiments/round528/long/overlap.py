from pathlib import Path
import numpy as np
for f in sorted(Path('.').glob('*_2800_*_70.npz')):
 g=Path('../../round518/breath')/('r518_5' if '_1.25_' in f.name else 'r518_4')/f.name.replace('2800','2100').replace('.npz','.trace.npz')
 if not g.exists():print('missing',g);continue
 a,b=np.load(f),np.load(g)
 print(f.name,{k:float(abs(a[k][:2101]-b[k]).max()) for k in b.files})
