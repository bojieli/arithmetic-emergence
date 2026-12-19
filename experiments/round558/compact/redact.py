from pathlib import Path
from evaluate import t,d,r,w,field
import numpy as np,hashlib
host=Path('/public-tools/r558').is_dir()
root=Path('.') if host else Path('data')
refroot=Path('../r544') if host else Path('../../round544/compact/data')
ref=np.load(refroot/'a_0_0_rest_2_0.05_1100.npz')
uni=np.load(refroot/'b_260_0_flat_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def score(a,N=64,l=1):
 g=field(a,0,N,l);u=field(uni,0,N,l)
 v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
 return 1e6*(slope(a['phi']-uni['phi'])/slope(ref['phi'])-w@(g-u)-kin)
J=[0,1,2,-2,-1]
def get(k):
 return [np.load(root/f'{k}b_260_{j}_blind_2_0.05_1100.npz') for j in J]
def assemble():
 vals=np.array([score(a) for a in get('')])
 y=vals[:,r==88].reshape(5)
 s=np.stack([a['fixed_64_2'][:,:2]/a['fixed_64_0'][:,:2] for a in get('w_')],axis=2)
 assert s.shape==(681,2,5)
 d=np.stack([a['fixed_64_1'][:,:2]/a['fixed_64_0'][:,:2] for a in get('w_')],axis=2)
 return y-y.mean(),s,d
if __name__=='__main__':
 y,s,d=assemble()
 if host:
    np.savez_compressed('blind.npz',y=y,s=s,d=d)
    print(hashlib.sha256(Path('blind.npz').read_bytes()).hexdigest())
 else:
    q=np.load('blind.npz')
    print('redaction check',np.max(abs(q['y']-y)),np.max(abs(q['s']-s)),np.max(abs(q['d']-d)))
