import sys
sys.path.insert(0,'../../round913/cubic')
from grid import *
def layer(r):
    a=np.array([T[np.roll(q,-s)]for s in r])
    w=1/a.sum(0)
    U=(a*w).mean(1)
    B=np.eye(3)[:,:,None]*a.mean(1)[:,None,:]-(a[:,None,:,:]*a[None,:,:,:]*w).mean(2)+U[:,None,:]*U[None,:,:]/w.mean(0)
    return B.transpose(2,0,1)
def bounds(r):
    a=layer(r)
    k=np.trace(a,axis1=1,axis2=2)/3
    l=3/np.trace(np.linalg.inv(a),axis1=1,axis2=2)
    return k,l
if __name__=='__main__':
    for r in [[0,0,j] for j in [0,1,2,3,4,5,8,10,25,125]]+[[0,1,2],[0,2,4]]:
        k,l=bounds(r)
        print(r,k.min(),l.max(),l.max()-k.min(),k.argmin(),l.argmax())
