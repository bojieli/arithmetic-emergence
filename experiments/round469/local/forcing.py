import numpy as np
# 625-cell orig with extra λ/4 Σundirected horizontal edges (X_i−X_j)^4.
from jets import nb
def run(lam,rate):
    q=np.ones(625)
    f=np.eye(625)[125]
    def acc(q):
        d=q[:,None]-q[nb]
        return f-q*((q[:,None]+q[nb])*d).sum(1)/16-lam*(d[:,:4]**3).sum(1)
    assert 125 in nb[0,:4] and 0 in nb[125,:4]
    prev=q
    cur=q+.5*acc(q)/rate**2
    out=[]
    for s in range(1,2*rate+1):
        if s in [rate//8,rate//4,rate//2,rate,2*rate]:out.append(cur[0]-1)
        prev,cur=cur,2*cur-prev+acc(cur)/rate**2
    return np.array(out)
for rate in [128,256,512]:
    diff=run(.25,rate)-run(0,rate)
    t=np.array([.125,.25,.5,1,2])
    print(rate,diff,diff/t**8*448)
