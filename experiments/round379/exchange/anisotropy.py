# Identify constant symmetric stress kernels without assuming rotational symmetry.
import numpy as np
rng=np.random.default_rng(3792)
def unit(n):
    v=rng.normal(size=n)
    return v/np.linalg.norm(v)
i,j=np.triu_indices(4)
a,b=np.triu_indices(10)
def row(x,y):
    X=x[i]*x[j]; Y=y[i]*y[j]
    return (X[a]*Y[b]+X[b]*Y[a])/(1+(a==b))
def profile(rows):
    m=np.array(rows)
    s=np.linalg.svd(m,compute_uv=False)
    rank=(s>s[0]*1e-10).sum()
    return rank,55-rank,s[rank-1]/s[0]
def clock(u):
    x=np.r_[1,u*unit(3)]
    return row(x,x)
def radiation(n):
    t=unit(3)
    t-=n*(t@n)
    return row(np.r_[1,n],np.r_[0,t/np.linalg.norm(t)])
def rays(ns):
    return [radiation(n) for n in ns for _ in range(6)]
common=rays([unit(3) for _ in range(50)])
for speeds in [[0,.31],[0,.22,.31],[0,.22,.31,.6],[0,.22,.31,.6,.8]]:
    rows=[clock(u) for u in speeds for _ in range(80)]
    print('speeds',speeds,'clock',profile(rows),'with null',profile(rows+common))
assert profile(rows)[0]==35
for ns in [[*np.eye(3)], [*np.eye(3),*-np.eye(3)], [unit(3) for _ in range(6)],[unit(3) for _ in range(7)], [unit(3) for _ in range(10)]]:
    print('directions',len(ns),profile(rows+rays(ns)))
m=np.array(rows+common)
assert profile(m)[0]==54
u,s,v=np.linalg.svd(m,full_matrices=False)
eta=np.array([1,-1,-1,-1])
# (x.y)^2 - x^2 y^2
W=np.diag(eta[i]*eta[j]*(2-(i==j).astype(int)))-np.outer(eta[i]*(i==j),eta[i]*(i==j))
h=W[a,b]
print('null vector residual',abs(m@h).max(),'alignment',abs(v[-1]@h)/np.linalg.norm(h))
assert abs(m@h).max()<1e-10 and abs(v[-1]@h)/np.linalg.norm(h)>1-1e-10
