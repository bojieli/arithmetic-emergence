import sys
sys.path.insert(0,'../../round609/commuting')
from equilibrium import *
import equilibrium as E
def setpair(law):
    E.b=sorted(h1)[int(law=='s')]
    E.weights=np.array([2,2,1])
    E.neutral=np.array([[1,-1,0],[-1,2,-1],[0,-2,2]])/8
    mixed.weights=E.weights
    E.M.cache_clear()
    mixed.M=E.M
def case(law,h=.5,N=4,Q=None,R=400):
    setpair(law)
    r,Y,w,Q0=base('weak',N,h,R)
    Y[:,1]*=np.array([np.sqrt(5/2),0,0])
    if Q is None:Q=Q0
    X,omega,it=solve(Y,r,w,1,Q)
    assert np.max(abs(X[:,1:9,1:]))<1.e-9
    norm=np.sqrt((np.sum((X[0,0]-1)**2*E.weights)+2*np.sum(X[0,1:]**2*E.weights)+2*(omega/.4)**2*np.sum(X[0,1:]**2*E.weights*np.repeat(np.arange(1,N+1)**2,2)[:,None]))/5)
    print(law,h,N,Q,omega,it,norm,X[0,0],X[0,1],flush=True)
    np.savez_compressed(f'{law}_{h}_{N}_{Q:.5f}.npz',r=r,w=omega,A=X,Q=Q)
    return norm
if __name__=='__main__':
 for law in ['b','s']:case(law)
