from pathlib import Path
from evaluate import t,d,r,w,field
import numpy as np,hashlib
host=Path('/public-tools/r566/far').is_dir()
root=Path('.') if host else Path('data')
refroot=Path('../../r540/far') if host else Path('../../../round540/compact/far/data')
ref=np.load(refroot/'a_0_0_rest_2_0.05_1100.npz')
uni=np.load(refroot/'b_300_0_flat_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def score(a,N=64,l=1):
 g=field(a,0,N,l);u=field(uni,0,N,l)
 v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
 return 1e6*(slope(a['phi']-uni['phi'])/slope(ref['phi'])-w@(g-u)-kin)
J=range(5)
def get(k):
 return [np.load(root/f'{k}b_300_{j}_blind_2_0.05_1100.npz') for j in J]
def assemble(ids):
 files=[np.load(root/f'spatial_b_300_{j}_blind_2_0.05_1100.npz') for j in ids]
 return {k:np.stack([f[k] for f in files],axis=3) for k in ('variance','intensity','raw')}
if __name__=='__main__':
 import sys
 name=sys.argv[1]
 out=assemble(range(-6,0) if name=='cal' else range(5))
 np.savez_compressed(name+'.npz',**out)
 print(hashlib.sha256(Path(name+'.npz').read_bytes()).hexdigest())
