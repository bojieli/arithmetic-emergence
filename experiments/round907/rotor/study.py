import sys
sys.path.insert(0,'../../round889/plane')
sys.path.insert(0,'../../round734/local')
import rotor
from certify import *
vertices,left,_,_=rotor.graph(4)
head,q=rotor.run(left,np.tile([0,2],(N,1)),np.zeros(N,int))
assert len(q)==250 and np.all(np.bincount(q)==2)
A=T.mean()
Harm=c*c
target=(A*Harm)**.25
def folded(n):
    axis=np.arange(n)
    f=np.minimum(axis,n-axis)
    a=q[(f[:,None]+f)%len(q)]
    for j in [0,1]:
        assert np.all((idx[:,a]==np.roll(a,-1,j)).any(0))
    return np.array([a,a])
def solve_some(a,g):
    y=np.empty((len(g),14))
    for i,u in enumerate(g):
        k=lib.solve(a.shape[1],np.ascontiguousarray(T[a,u]),y[i],1e-8)
        assert k<2000
    return y
if __name__=='__main__':
 print(len(head),len(q),A,Harm,target,target**2)
 for n in [32,64,128,256]:
    y=tensor(folded(n))
    print(n,'speed K line parallel transverse branch W neutralLabelGap labelGap cor',*score(y,n)[:10],flush=True)
    np.save(f'fold{n}.npy',y)
