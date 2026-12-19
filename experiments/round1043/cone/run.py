import numpy as np,subprocess,sys
from pathlib import Path
c=.712768189823743
cases={969:(35000,.04),990:(67500,.04),985:(70000,.02),1014:(229500,.02)}
def solve(k,hs):
    tab=np.load(next(Path('../../round'+str(k)).glob('*/walk.npz')))
    pos,h=cases[k]
    half=int(np.ceil((1.45*720+178)/h))+4
    v=tab['v'][pos-half:pos+half+1];n=len(v)
    B=tab['T'][v]
    A=(1/(1/B).mean(0)).mean()
    high=1/(1/B.mean(1)).mean()
    H=(1/(1/B).mean(0))
    chi=np.cumsum(H/B-1,axis=0)
    chi-=chi.mean(0)
    ids=tab['ids']
    M=(4*np.eye(125)-np.eye(125)[ids[:,1:]].sum(1))/8
    m=np.linalg.eigvalsh(M)[1]
    e=np.mean(chi*(chi@M))
    f=np.min(B)
    print('cell',k,n,A,high,1e6*(np.sqrt(A)/c-1),m,f,e,flush=True)
    raw=subprocess.check_output(['./solver',str(n),*map(str,hs)],input=ids.astype('i').tobytes()+B.T.tobytes())
    for line in raw.decode().splitlines():
        h,it,flux,ax,p,r,d=map(float,line.split())
        K=ax+p
        assert abs(flux-K)<1.e-8 and d<1.e-8
        print(k,h,int(it),np.sqrt(K),p/K,(K-A)*(high-K)/(K*(high-A)),(np.sqrt(K)/c-1)*1e6,p,r,d,flush=True)
if __name__=='__main__':solve(int(sys.argv[1]),sys.argv[2:])
