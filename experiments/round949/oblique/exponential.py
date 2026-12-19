from check import *
from scipy.linalg import eigvals
def maxgrowth(r,theta,kappa):
    n=len(r)
    # site and forward edge midpoints, internal graph disabled
    # continuous generator in scaled time
    q=(1j*theta/n-kappa)/2
    plus=np.exp(q)
    minus=np.exp(-q)
    s=np.sqrt(r)
    D=np.diag(s)@(plus*np.roll(np.eye(n),-1,axis=0)-minus*np.eye(n))
    P=(plus*np.eye(n)-minus*np.roll(np.eye(n),1,axis=0))@np.diag(s)
    # squared problem, dominant real growth
    root=np.sqrt(eigvals(P@D))
    return np.max(root.real)/kappa
if __name__=='__main__':
    unique={}
    for r in tour.T:unique.setdefault(canonical(r),r)
    print('kappa,max normalized growth for cell phases 0,0.3,2.9; equivalent uncoupled equal-axis 3D diagonal at total weight sqrt(3) kappa')
    for kappa in [.01,.005,.002,.001,.0005,.00025]:
        print(kappa,*[max(maxgrowth(r,theta,kappa) for r in unique.values()) for theta in [0,.3,2.9]],flush=True)
