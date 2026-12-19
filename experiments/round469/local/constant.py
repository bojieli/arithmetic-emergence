from jets import *
from flint import nmod_mat
H=np.stack([a for t,a in coeff.items() if len(t)<=1])
U=np.zeros((17,625),dtype=int)
U[1,0]=pow(2,-1,p)
for d in range(2,len(U)):
    U[d]=((U[d-1,nb].sum(1)-6*U[d-1])*pow(8*2*d*(2*d-1),-1,p))%p
idx=np.unique([j for t in coeff for j in t])
W=U[:,g[:,idx]]
def designs(order):
    terms=[t for t in coeff if len(t)==order]
    T=np.searchsorted(idx,terms)
    weights=np.stack([coeff[t] for t in terms])
    rows=[]
    for deg in range(order,17):
        # sum all ordered time index assignments to the variables of each monomial
        A=np.zeros((625,len(T)),dtype=int)
        for parts in combinations(range(1,deg),order-1):
            ds=np.diff((0,)+parts+(deg,))
            a=W[ds[0]][:,T[:,0]]
            for i in range(1,order):a=a*W[ds[i]][:,T[:,i]]
            A+=a
        rows.append((A@weights)%p)
    return rows
quad=designs(2)
cubic=designs(3)
def rank(A):return nmod_mat(np.vstack(A).tolist(),p).rank()
for d in range(3,17):
    r2=rank([H]+quad[:d-1])
    r3=rank([H]+quad[:d-1]+cubic[:d-2])
    print('force t^',2*d,'quadratic',r2,'total',r3)
    if r2==15 and r3==38:break
