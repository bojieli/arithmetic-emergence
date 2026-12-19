import numpy as np
rng=np.random.default_rng(4531)
n=625
x,y,w,z=np.indices((5,)*4).reshape(4,n)
def idx(*a):return np.ravel_multi_index(a,(5,)*4,mode='wrap')
inv=idx(-x,-y,-w,x*y-z)
reps=np.flatnonzero(inv>np.arange(n))
diff=idx(x-x[:,None],y-y[:,None],w-w[:,None],z-z[:,None]-x[:,None]*(y-y[:,None]))
def matrix(row):
    out=row[diff]
    np.fill_diagonal(out,-row.sum())
    return out
def random_law():
    m=np.zeros(n)
    m[reps]=rng.uniform(-.002,0,312)
    m[[125,25,5]]-=.125
    m[inv[reps]]=m[reps]
    return matrix(m)
def simulate(Q,M):
    def acc(Y):return -.5*Y*(M@(Y**2))
    prev=Q
    cur=Q+acc(Q)/(2*128**2)
    for _ in range(255):
        prev,cur=cur,2*cur-prev+acc(cur)/128**2
    return cur[0]-1
M=random_law()
assert np.allclose(M,M.T)
h=1/16
def read(sign):
    # Single detector at identity
    inp=1+sign*h*np.eye(n)[reps]
    return (-.5*inp[:,0]*((inp**2)@M[0]))+rng.normal(0,1e-7,len(reps))
row=np.zeros(n)
row[reps]=-(read(1)-read(-1))/(2*h)
row[inv[reps]]=row[reps]
est=matrix(row)
Q=1+rng.normal(0,.12,n)
actual,pred=simulate(Q,M),simulate(Q,est)
print('probe pairs',len(reps),'offdiag max',abs(est[0,1:]-M[0,1:]).max(),'diag error',est[0,0]-M[0,0])
print('actual pred relative',actual,pred,abs((actual-pred)/actual))
