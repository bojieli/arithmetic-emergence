from jets import *
from flint import nmod_mat
def rank(a):return nmod_mat(np.vstack(a).tolist(),p).rank()
H=np.stack([a for t,a in coeff.items() if len(t)<=1])
rng=np.random.default_rng(469)
src=np.eye(625,dtype=int)[0]
quad=np.stack([a for t,a in coeff.items() if len(t)==2])
print('target',rank([H,quad]))
A=[H];C=[H]
for k in range(8):
    for t in range(4):
        v=src*rng.integers(p)
        for q in range(k):v=(v[nb].sum(1)+src*rng.integers(p))%p
        A.append(probe([v,v]))
        C.append(probe([v,v,v]))
    print(k,rank(A),rank(A+C))
print('rational target',fmpz_mat(np.vstack((H,quad)).tolist()).rank())
