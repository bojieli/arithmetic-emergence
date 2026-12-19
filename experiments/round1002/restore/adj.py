import sys,subprocess,numpy as np
from pathlib import Path
q=sys.argv[1]
sys.argv=['',q,'loaded','.0625']
exec(Path('simulate.py').read_text().split('z=np.load')[0])
obs=np.load(f'obs_{q}.npy')
v=np.stack([obs[:,:,cl==k].sum(2)for k in range(65)],2)
raw=subprocess.check_output(['./adj'],input=idx.astype('i').tobytes()+f.tobytes()+v.tobytes())
a=np.frombuffer(raw,'d').reshape(6,-1)
np.savez_compressed(f'kernel_{q}.npz',B=a[:,:2176*16+1],H=a[:,2176*16+1:])
