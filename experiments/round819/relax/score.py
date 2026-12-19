import sys,numpy as np
sys.path.insert(0,'../../round815/disorder')
from ensemble import fast,idx,T,b,moves,N,c
C=1/T;u=C.mean();floor=1/u
assert abs(floor-c*c)<1e-15
C2=1/np.random.default_rng(819).permutation(b)[moves]
def evaluate(src,dest):
 with open(src) as f,open(dest,'w') as out:
    header=next(f).strip().split()[:-1]
    print(*header,'gap distinct holes occupancyL1 Wrms Wmax allMax speciesMax coherence unseenGap unseenWrms',file=out)
    for row in f:
        t=row.split();p=np.frombuffer(bytes.fromhex(t[-1]),'u1')
        L,seed,k,preserve,mode,sweep=map(int,t[:6])
        if sweep==0 and preserve==0 and k==6 and mode=={"bufferpaths.txt":6,"fluxpaths.txt":1}.get(src,0):
            start=p
        if sweep==0:assert np.array_equal(p,start)
        assert len(p)==L
        a=idx[:,p]==np.roll(p,-1)
        assert np.all(a.sum(0)==1)
        if sweep==0:counts=a.sum(1)
        if preserve:assert np.array_equal(counts,a.sum(1))
        n=np.bincount(p,minlength=N)
        z=n@C/L;v=1/z
        z2=n@C2/L;v2=1/z2
        K=v.mean();gap=K/floor-1
        assert abs(K-float(t[-2]))<2e-14
        assert abs(gap-(((z-u)/u)**2*u/z).mean())<1.e-14
        m=fast(v);m2=fast(v2)
        d=(n>0).sum()
        print(*t[:-1],gap,d,N-d,np.mean(abs(n*N/L-1)),m[3],m[4],m[9],m[11],m[8],v2.mean()/floor-1,m2[3],file=out)
if __name__=='__main__':evaluate('paths.txt','data.txt')
