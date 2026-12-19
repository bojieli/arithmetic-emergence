import numpy as np
from experiment import initial,base,n,i,j,o,x,y,b
u=np.arange(625).reshape(5,5,5,5).transpose(0,1,3,2).reshape(-1,5)
xx,yy,z=np.indices((5,5,5))
def ids(*a):return np.ravel_multi_index(a,(5,5,5),mode='wrap').ravel()
nb=np.array([ids(xx+d,yy,z) for d in (-1,1)]+[ids(xx,yy+d,z+xx*d) for d in (-1,1)])
c=np.exp(2j*np.pi*np.arange(5)/5)
def force(X,k):
    f=base(X)
    if k:
        A=(X[u]-1)@c
        pair=A[nb].conj()
        f[u]-=k*(((A[None,:]*pair).imag*pair).sum(0)[:,None]*c).imag
    return f

def run(X,k,rate,time):
    prev=X
    cur=X+force(X,k)/rate**2/2
    for _ in range(1,time*rate):
        prev,cur=cur,2*cur-prev+force(cur,k)/rate**2
    return cur
if __name__=='__main__':
    for rate in (64,128):
        for idx in ([o],[x+i],[o,x],[o,x+i]):
            gap=[]
            for a in [1/8,1/16,1/32]:
                X=initial(*[(q,a) for q in idx])
                d=run(X,.25,rate,2)-run(X,0,rate,2)
                gap.append(d[0])
                print(rate,idx,a,d[0],abs(d).max())
            if idx==[o,x+i]:print('exponents',np.log2(np.divide(gap[:2],gap[1:])))
    a=1/8
    X=initial((o,a),(x+i,a))
    # Control at identical amplitudes along the same w plane changes the orig force too.
    delta=force(X,.25)[0]-force(X,0)[0]
    estimate=-delta/(a**3*c[1].imag**2)
    Y=initial((o,.12),(i,-.21),(j,.05),(x,.08),(y,.15),(b,-.06),(x+i,-.14))
    print('delta estimate',delta,estimate)
    for rate in [64,128,256]:
        null,true,pred=[run(Y,k,rate,4)[0]-1 for k in [0,.25,estimate]]
        print(rate,null,true,pred,'ratio',abs((true-pred)/(true-null)))
