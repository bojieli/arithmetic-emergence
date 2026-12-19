from model import *
sys.path.insert(0,'../../round786/speeds')
from scipy.sparse.linalg import LinearOperator,cg
p=np.load('winner.npy')
w=np.roll(vc.reshape(5,5,5),(1,1),axis=(1,2)).ravel()
a=media[7];B=1/np.mean(1/a,axis=0)
l,u=np.linalg.eigh(C)
c0=np.sqrt(B.mean())
# exact two-layer low-frequency corrector has opposite signs r,-r.
for h in [0,.02]:
    c=[];weights=[]
    for lam in np.unique(np.round(l,10)):
        v=u[:,np.round(l,10)==lam]
        # z_{i+1}−z_i = ±t, z_i = ∓t/2; energy = bmean*(v²+t²) + (a0−a1)*v*t + h²/4 t(K−λ)t
        D=np.diag(a.mean(0)); rhs=(a[0]-a[1])[:,None]*v*.5
        K=v.T@D@v-rhs.T@np.linalg.solve(D+h*h/4*(C-lam*np.eye(125)),rhs)
        eig,r=np.linalg.eigh(K)
        if h==0:assert np.max(abs(K-v.T@(B[:,None]*v)))<1e-12
        c.extend(np.sqrt(eig)); weights.extend((r.T@v.T@w)**2/125)
    d=np.array(c)/c[0]-1;weights=np.array(weights)
    print('h',h,'neutral',c[0],'max',max(abs(d)),'weighted',np.sqrt(weights@(d*d)),'above 5%',sum(weights[abs(d)>.05]))
print('omit training min',min(test(p[24:88],fit(np.delete(p[:24],i,axis=0))).mean()for i in range(24)))
