from probe import *
def certified(nw,T=160,step=2,robust=False):
    return np.loadtxt(f'w{125*nw}_{T}_{step}_{int(robust)}.txt')/1e18
rng=np.random.default_rng(628)
def test(nw):
    M,C=make(nw);N=len(M)
    R=ranks(nw)
    t,W=weights(nw)
    W=certified(nw)
    e=levels(nw)
    H=design(e,t)[:,1:]
    B=H@kernels(M)[1]/N
    allmodels={'native':M,'abelian':C,'carryZ':carry(M,nw,2)}
    if nw==5:allmodels['carryW']=carry(M,nw,3)
    ref=kernels(M)[1][1:3]/R[:,None]
    eps=1e-7
    print('N',N)
    for name,L in allmodels.items():
        ev,K=kernels(L)
        assert max(abs(e-ev))<1e-12
        Z=K[1:3]/R[:,None]
        G=H@K/N
        scale=rng.uniform(.4,2,N);offset=rng.uniform(-4,4,N)
        sample=(G+rng.uniform(-eps,eps,G.shape))*scale+offset
        U=np.stack([retrieve(sample[:,rng.permutation(N)],W,R)[j] for j in range(2)])
        print(name,'source difference',abs(G[:,0]-B[:,0]).max(),'true distance',sortederr(Z,ref),'noisy retrieval error',sortederr(U,Z),'noisy distance',sortederr(U,ref))
        assert sortederr(U,Z).max()<4e-6
    X=kernels(M)[1]
    for j,r in enumerate(R,1):
        signs=np.sign(W[j]/r-W[0])
        q=retrieve(B+eps*signs[:,None],W,R)[j-1]
        print('adversary band',j,'actual source',q[0]-1,'max entry',max(abs(q-ref[j-1])))
    z=rng.uniform(-eps,eps,B.shape)
    q=retrieve(B+z,W,R)
    i=1 if nw==1 else 7
    q[:,i]=-np.delete(q,i,axis=1).sum(axis=1)
    print('one missing random noise max',abs(q-ref).max(axis=1))
    q=retrieve(B+eps*np.sign(W[1])[:,None],W,R)
    q[:,i]=-np.delete(q,i,axis=1).sum(axis=1)
    print('one missing adversarial error',abs(q-ref).max(axis=1))
    j,k=1,9*nw
    a,b=ref[:,j],ref[:,k]
    bins=lambda u:np.max(abs(a-b)*u)
    print('two missing example j k',j,k,'change under averaging pair preserving sum',bins(.5))
    for T in (48,64,80,96,120,160):
        u,w=weights(nw,T)
        y=B[:len(u)]
        v=retrieve(y+eps*np.sign(w[2]/R[1]-w[0])[:,None],w,R)
        print('short T',T,'adversarial second',abs(v-ref).max(axis=1))
    for mode in (0,1):
        W=certified(nw,160,2,mode)
        for step in [1e-8,1e-6,1e-5,1e-4,1e-3]:
            y=design(e,t*(1+step))[:,1:]@X/N
            v=retrieve(y,W,R)
            print('stretch',mode,step,abs(v-ref).max(axis=1))
        for jitter in [1e-7,1e-6,1e-5]:
            y=design(e,t+rng.uniform(-jitter,jitter,len(t)))[:,1:]@X/N
            print('jitter',mode,jitter,abs(retrieve(y,W,R)-ref).max(axis=1))
        for rel in [1e-7,1e-5,1e-4]:
            y=design(e*(1+rel*np.cos(np.arange(len(e))))**2,t)[:,1:]@X/N
            print('spectral',mode,rel,abs(retrieve(y,W,R)-ref).max(axis=1))
    for m in (8,16,32,64):
        # One finite symmetric square forcing pulse before the response clock starts
        h=1/m
        a=np.sinc(np.sqrt(e)*h/(2*np.pi))
        y=H@(X*a[:,None])/N
        v=retrieve(y,certified(nw),R)
        print('pulse width',h,'error',abs(v-ref).max(axis=1),'corrected',abs(v/a[1:3,None]-ref).max(axis=1))
if __name__=='__main__':
 for nw in (1,5):test(nw)
