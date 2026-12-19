import sys,subprocess,numpy as np
from pathlib import Path
q=sys.argv[1]
sys.argv=['',{'l':'weak','m':'mixed','p':'pure'}[q],'1','.0625','2184']
src=Path('../../round946/impulse/high.py').read_text().split('q=subprocess')[0]
exec(src)
assert L==2429
obs=np.load(f'obs_{q}.npy')
v=np.stack([obs[:,:,cl==k].sum(2)for k in range(65)],2)
raw=subprocess.check_output(['./adj'],input=idx.astype('i').tobytes()+f.tobytes()+v.tobytes())
a=np.frombuffer(raw,'d').reshape(5,-1)
np.savez_compressed(f'kernel_{q}.npz',B=a[:,:2176*16+1],H=a[:,2176*16+1:])
