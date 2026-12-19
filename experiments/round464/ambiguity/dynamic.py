from rank import *
x,y,z,w=np.indices((5,)*4).reshape(4,-1)
idx=lambda *a:np.ravel_multi_index(a,(5,)*4,mode='wrap')
nn=np.arange(625)
adj=np.zeros((625,625))
for j in [-1,1]:
    for nb in [idx(x+j,y,z,w),idx(x,y+j,z+x*j,w),idx(x,y,z,w+j)]:
        adj[nn,nb]=1
lam,U=np.linalg.eigh(adj)
U=U[:,abs(lam-1)<1e-6]
E=U@U.T
def chi(E):
    N=O=0
    for p in group():
        q=p[p]
        a,b,c,d=[E[nn,t].sum() for t in (p,q,p[q],q[q])]
        N+=(a**4+6*a*a*b+3*b*b+8*a*c+6*d)/24
        if p[0]==0: O+=(a*a+b)/2
    return N/10000,O/16
if __name__=='__main__':print(chi(E))
