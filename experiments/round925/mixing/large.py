from grow import *
from cell import H
sys.path.insert(0,'../../round734/local')
import rotor
_,L,_,_=rotor.graph(4)
_,q=rotor.run(L,np.tile([0,2],(N,1)),np.zeros(N,int))
for X in [H[:,0],moves[q,np.argmin(moves[q[0]])]]:
    word=np.r_[X,0,X[::-1]]
    v=np.array([0,idx[0,0]])
    for j in range(1,3):
        v=moves[word[None,:],v[:,None]].ravel()
        assert np.all((idx[:,v]==np.roll(v,-1)).any(0))
        n=len(v)
        r=np.bincount(v)/n
        d=1/(r@(1/T))
        h=2.5/n
        gamma=T.min()*4*(np.sin(np.pi/n)/h)**2
        # compute Q without storing n*125 table
        Q=0
        for g in range(N):
            z=h*np.cumsum(d[g]/T[v,g]-1)
            Q=max(Q,np.var(z))
        e=mass.max()*Q/(1-mass.max()/gamma)
        w=np.concatenate([np.linalg.eigvalsh(V0.T@(d[:,None]*V0)) for V0 in Vblocks])
        low=max(0,1-np.sqrt((w.min()+e)/(d.mean()-e)),np.sqrt((w.max()-e)/(d.mean()+e))-1)
        high=max(1-np.sqrt((w.min()-e)/(d.mean()+e)),np.sqrt((w.max()+e)/(d.mean()-e))-1)
        print(len(word),n,'speed min max projected Q upperKerr lower upper',np.sqrt(d.mean()),np.sqrt(d.min()),np.sqrt(d.max()),fast(d)[9],Q,e,low,high,flush=True)
