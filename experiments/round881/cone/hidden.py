from finite import *
from scipy.optimize import linprog
a=V@V.T
P=np.eye(N)-np.linalg.pinv(a*a,rcond=1e-9)@(a*a)
R=1/T
edges=np.array([(i,j)for i in range(N) for j in idx[:,i]if i<j])
B=np.eye(N)[edges].mean(1).T
def check(d):
    # limiting occupancy using 2-edge loops
    a=1/(1+d)
    r=a*R.mean()/a.mean()
    pi=np.linalg.solve(R.T,r)
    if pi.min()<=0:return
    result=linprog(np.zeros(len(edges)),A_eq=B,b_eq=pi,bounds=(.00001,None),method='highs')
    return result.x if result.success else None
rng=np.random.default_rng(881)
best=0
for j in range(201):
    d=P@(rng.normal(size=N) if j else np.eye(N)[0])
    d/=max(abs(d))
    lo=0;hi=.5
    for _ in range(17):
        x=(lo+hi)/2
        w=check(x*d)
        if w is None:hi=x
        else:lo=x
    w=check(lo*d)
    pi=B@w
    D=1/(pi@R);D/=D.mean()
    q=fast(D)
    assert q[4]<1e-6
    if q[9]>best:
        best=q[9];save=w
        print('j',j,'rel deviation',lo,'W block',q[4],'worst all',q[9],'occupation range',pi.min(),pi.max(),flush=True)
np.savetxt('weights.txt',save)

print('total length, W-block max gap, largest other gap, mean-neutral speed')
for l in [1000,10000,100000,1000000,10000000,100000000,1000000000]:
    count=np.maximum(np.rint(l*save).astype(int),1)
    z=B@count/count.sum()
    d=1/(z@R)
    q=fast(d)
    print(2*count.sum(),q[4],q[9],np.sqrt(d.mean()))
    if l==1000000:
        np.savetxt('multiplicities.txt',np.column_stack([edges,count]),fmt='%d',header='i j multiplicity in EACH direction')
        adj=np.zeros((N,N),int)
        for (i,j),m in zip(edges,count):adj[i,j]=adj[j,i]=m
        # Verify connected graph and consistency between visit counts and arithmetic
        assert np.linalg.matrix_rank(np.diag(adj.sum(0))-adj)==N-1
        assert np.max(abs(adj.sum(0)/adj.sum()-z))<1e-15
