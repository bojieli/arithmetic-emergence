from basis import *
from collections import Counter
from itertools import product
lookup={tuple(t):k for k,o in enumerate(B.values()) for t in o}
norms=[]
def obtain(pairs):
    v=np.zeros(len(B))
    for choice in product(range(2),repeat=4):
        term=[pair[c] for pair,c in zip(pairs,choice)]
        for t in g[:,term]:
            tt=tuple(sorted(t))
            if tt[0]==0:
                v[lookup[tt]]+=(-1)**sum(choice)
    v/=np.array([len(o) for o in B.values()])
    assert np.linalg.norm(M@v)<1e-10
    a=U.T@v
    norms.append(np.linalg.norm(a))
    return a/np.linalg.norm(a)
p=obtain([(125,500)]*2+[(25,100)]*2)
e=obtain([(0,1)]*4)
mix=p+.1*e
np.save('positive.npy',.01*mix/np.linalg.norm(mix))
q=np.random.default_rng(4802).normal(size=625)
def energy(x):
    sq=(x[g[:,125]]-x[g[:,500]])**2*(x[g[:,25]]-x[g[:,100]])**2
    ew=(x-x[g[:,1]])**4
    return .01*(sq.sum()/norms[0]+.1*ew.sum()/norms[1])/np.linalg.norm(mix)
grad=sum((a@U@np.load('positive.npy'))*np.prod(q[list(t)]) for t,a in coeff.items())
h=1e-5
fd=(energy(q-np.eye(625)[0]*h)-energy(q+np.eye(625)[0]*h))/(2*h)
print('force',grad,'FD',fd,'error',grad-fd)
assert abs(grad-fd)<1e-8
