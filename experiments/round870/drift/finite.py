from pathlib import Path
import sys
root=Path('../../round858/memory')
src=(root/'nonlinear.py').read_text().replace("Path('long.py')","(root/'long.py')").replace("Path('fold.py')","(root/'fold.py')").replace('for a in [0,1,-1,.25,-.25]:','for a in [0,1,-1]:')
exec(src.split('np.savez')[0])
a=np.array(Z).reshape(3,T+1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
ref=a[0,0]/np.linalg.norm(a[0,0])
np.savez_compressed(f'{tag}_{dt}.npz',phase=ph,norm=np.linalg.norm(a,axis=2),z=a@ref.conj())
