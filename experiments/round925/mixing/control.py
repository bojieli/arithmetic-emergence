from grow import *
from cell import H
# one-generator homogenized limit
v=1/(1/T[::25]).mean(0)
print('one limit min mean max speed, projected max',np.sqrt(v.min()),np.sqrt(v.mean()),np.sqrt(v.max()),fast(v)[9])
for length,X in [(251,np.r_[H[:,0],0]),(501,None)]:
    if X is None:
        sys.path.insert(0,'../../round734/local')
        import rotor
        _,L,_,_=rotor.graph(4)
        _,q=rotor.run(L,np.tile([0,2],(N,1)),np.zeros(N,int))
        inv=np.argmin(moves[q[0]])
        X=moves[np.r_[q,q[0]],inv]
    law=np.r_[X,X[-2::-1]]
    assert (idx[:,law[:-1]]==law[1:]).any(0).all() and len(law)==length
    bins=np.bincount(law)
    print(length,'min max occupation and TV distance',bins.min(),bins.max(),abs(bins/length-1/125).sum()/2)
    for k in [1,2,3]:
        d=(1-length**(-k))*np.mean(1/T) + length**(-k)/T[0]
        e=fast(1/d)
        print(length,k,'max label, projected',e[11],e[9])
