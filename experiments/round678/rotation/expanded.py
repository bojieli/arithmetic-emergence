from bank import *
from selectpairs import pairs
from prepare import make
def qorbit():
    # (x,y,z) -> (y,-x,z-xy)
    alt=ref[(y%5)*5+(-x)%5]*np.exp(-4j*np.pi*x*y/5)
    return np.array([alt[(x+i)%5*5+(y+j)%5]*np.exp(4j*np.pi*i*y/5) for i in range(5) for j in range(5)])
def check():
    d,e,f=np.unravel_index(np.arange(125),(5,5,5))
    ids=e*25+(-d)%5*5+(f-d*e)%5
    assert np.max(abs(M[np.ix_(ids,ids)]-M))<1.e-12
    W=np.row_stack([orbit,qorbit()]) if hasattr(np,'row_stack') else np.vstack([orbit,qorbit()])
    assert np.max(abs(dense(2)@W.T-mu*W.T))<1.e-12
    assert np.max(abs(W@W.conj().T-12.5*np.eye(50)))<12.5-1.e-6
    assert all(abs(calculate(U.conj().T@z/12.5)[0]-.09933901668)<1.e-7 for z in W)
def gen():
    C,Z=map(np.concatenate,zip(*bank()))
    for start in range(0,len(C),10000):
        q=slice(start,start+10000)
        Z[q,1]=np.maximum(Z[q,1],np.max(abs(C[q]@U.T@qorbit().conj().T)**2,axis=1)/12.5**2)
    return C,Z
if __name__=='__main__':
    check()
    C,Z=gen()
    for i,(a,b) in enumerate(pairs(Z)):
        print(i,a,b,Z[a],Z[b],Z[b]-Z[a])
