import sys
sys.path.insert(0,'../../round665/rotation')
from init import *
def bank():
    rng=np.random.default_rng(678)
    for i in range(30):
        C=rng.normal(size=(10000,5,2))@np.array([1.,1j])
        C/=np.linalg.norm(C,axis=1,keepdims=True)
        a=C@U.T;b=abs(a)**2;g=a*a
        e=((b@K.T*b).sum(1)+((g@L.T)*g.conj()).sum(1)).real/25
        grad=4*(a*(b@K.T)+a.conj()*(g@L.T))@U.conj()/25
        grad-=C*np.sum(C.conj()*grad,axis=1,keepdims=True)
        overlap=np.max(abs(a@orbit.conj().T)**2,axis=1)/12.5**2
        drive=np.sum(abs(g@H.T@near.conj())**2,axis=1)/25
        raw=(.5*np.sum((b@D.T)*b,axis=1)+.25*np.sum((g@B.T)*g.conj(),axis=1).real)/25
        power=np.sum(abs(g@Q.T)**2,axis=1)/25
        Z=np.stack([e,overlap,np.linalg.norm(grad,axis=1),drive,raw,power],axis=1)
        assert np.max(abs(Z[0]-calculate(C[0])))<1.e-9
        yield C,Z
if __name__=='__main__':
    C,Z=map(np.concatenate,zip(*bank()))
    print(np.percentile(Z,[0,.1,1,5,50,95,99,99.9,100],axis=0))
    np.savez('/tmp/r678.npz',C=C,Z=Z)
