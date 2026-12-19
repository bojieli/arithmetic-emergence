from dynamic import *
rng=np.random.default_rng(464)
B=np.array(list(group())).reshape(16,625,625)
inds=[];basis=U.copy()
for _ in range(64):
    col=np.argmax((basis**2).sum(1))
    inds.append(col)
    v=basis[col].copy()
    basis-=np.outer(basis@v,v/(v@v))
inds=np.array(inds)
