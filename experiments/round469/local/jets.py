from localrank import *
B=basis('ball')
coeff=matrices(B)
p=10007
g=G[:625]
assert np.all(g[:,0]==np.arange(625))
nb=g[:,ball[1:]]
def probe(rows):
    h=np.zeros((625,len(B)),int)
    for t,a in coeff.items():
        if len(t)==len(rows):
            from itertools import permutations
            h+=np.outer(sum(np.prod(np.stack([r[g[:,j]] for r,j in zip(rows,v)]),0)%p for v in permutations(t)),a)
    return h%p
if __name__=='__main__':
    from flint import nmod_mat
    H=np.stack([a for t,a in coeff.items() if len(t)<=1])
    rng=np.random.default_rng(469)
    src=np.eye(625,dtype=int)[0]
    for k in range(9):
        A=H
        for t in range(3):
            v=src*rng.integers(p)
            for q in range(k):v=(v[nb].sum(1)+src*rng.integers(p))%p
            A=np.vstack((A,probe([v,v]),probe([v,v,v])))
        print(k,nmod_mat(A.tolist(),p).rank())
