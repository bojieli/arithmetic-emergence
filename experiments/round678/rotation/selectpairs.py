import numpy as np
from bank import bank
def pairs(Z):
    E,O,G,D,B,P=Z.T
    r=E-44*D
    used=set()
    for center in [.40,.46,.52,.58,.64,.70]:
        def candidates(sign):
            q=np.where((sign*(E-center)>.025)&(sign*(E-center)<.085))[0]
            return q[np.argsort(sign*r[q])[-900:]]
        i,j=candidates(-1),candidates(1)
        d=lambda x:x[j][None,:]-x[i][:,None]
        de,do,dg,dd=map(d,(E,O,G,D))
        value=np.minimum(np.minimum(de/.105,do/.1),-dd/.00165)-.25*abs(dg)-.25*abs(de-.10)
        value[abs(dg)>.035]=-1
        for k in np.argsort(value.ravel())[::-1]:
            a,b=np.unravel_index(k,value.shape)
            p,q=i[a],j[b]
            if p not in used and q not in used:break
        used.update([p,q])
        yield p,q
if __name__=='__main__':
    Z=np.load('/tmp/r678.npz')['Z']
    for p,q in pairs(Z):print(p,q,Z[p],Z[q],Z[q]-Z[p])
