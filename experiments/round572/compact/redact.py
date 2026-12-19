from pathlib import Path
from evaluate import t,d,r,w,field
import numpy as np,hashlib
host=Path('/public-tools/r572').is_dir()
root=Path('.') if host else Path('data')
refroot=Path('../r544') if host else Path('../../round544/compact/data')
ref=np.load(refroot/'a_0_0_rest_2_0.05_1100.npz')
uni=np.load(root/'b_290_0_flat_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def score(a,N=64,l=1):
 g=field(a,0,N,l);u=field(uni,0,N,l)
 v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
 return 1e6*(slope(a['phi']-uni['phi'])/slope(ref['phi'])-w@(g-u)-kin)
J=range(5)
def get(k):
 return [np.load(root/f'{k}b_290_{j}_blind_2_0.05_1100.npz') for j in J]
def assemble():
 return np.stack([a['raw'] for a in get('spatial_')],axis=3)
if __name__=='__main__':
 raw=assemble()
 assert raw.shape==(681,2,2,5)
 np.savez_compressed('blind.npz',raw=raw)
 print(hashlib.sha256(Path('blind.npz').read_bytes()).hexdigest())
