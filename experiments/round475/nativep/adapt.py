from pathlib import Path
s=Path('../../round466/native/balance.py').read_text().split('def start')[0]
s=s.replace('from radial import Grid,newton,m,M,blockdiag','''import sys
from functools import lru_cache
p=int(sys.argv[1]);a=2
@lru_cache(None)
def raw(k):
    z=np.roll(np.eye(p),1,axis=1)
    return (np.diag(4-2*np.cos(2*np.pi*(k%p)*np.arange(p)/p))-z-z.T)/8
m=np.sqrt(np.linalg.eigvalsh(raw(a))[0])
@lru_cache(None)
def M(k):return raw(k)/m**2
def blockdiag(B):
    n=len(B)
    return sp.bsr_matrix((B,np.arange(n),np.arange(n+1)),shape=(n*B.shape[1],n*B.shape[1]))
''')
s=s.replace('2*N,5','2*N,p').replace('len(X),5,5','len(X),p,p').replace('range(5)','range(p)').replace('10*N','2*p*N').replace('N*10','N*2*p').replace('],5)*w','],p)*w').replace('[:5,:5]','[:p,:p]').replace('[5:10,5:10]','[p:2*p,p:2*p]').replace('np.eye(5)','np.eye(p)').replace('*10:j*10','*2*p:j*2*p').replace('np.pi/5','np.pi/p').replace('np.max(abs(X[:,:,2]))','np.max(abs(X[:,:,-1]))')
Path('balance.py').write_text(s)
