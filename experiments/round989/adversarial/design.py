import numpy as np
from itertools import permutations
def primitive(t,i):
    shift=150 if i==1 else 0
    v=np.zeros((5,2,len(t)))
    for j in range(5):
        start=220+315*j+shift
        for sign,k in [(1,start),(-1,start+120)]:
            u=np.clip((t-k)/80+.5,0,1)
            v[j,1]+=sign*u**3*(10+u*(-15+6*u))
            v[j,0]+=sign*(80*u**4*(2.5+u*(-3+u))+np.maximum(t-k-40,0))
    return v
def matrix(q,delay):
    k=np.load('../..//round987/adjoint/kernel_'+q+'.npz')
    H,F=primitive(np.arange(len(k['H'][0]))/16,delay).transpose(1,0,2)
    return (k['H']@H.T+k['B']@F[:,:k['B'].shape[1]].T)*3165.5
if __name__=='__main__':
    A,B=[np.stack([matrix(q,d)for q in 'lmp'])for d in [0,1]]
    vs=A[:,1]-A[:,1].mean(1,keepdims=True)
    _,s,v=np.linalg.svd(np.vstack([np.ones(5)*1000,vs]))
    x=v[-1]/abs(v[-1]).max()
    if x[0]<0:x=-x
    print('singulars',s,'A corrected row centered',vs)
    candidates=np.array(sorted(set(permutations([1,1,0,-1,-1]))))
    spread=np.ptp(vs@candidates.T,axis=0)
    y=candidates[np.argmax(spread)]
    np.save('weights.npy',np.stack([x,x,y]))
    for name,w,a in [('null',x,A),('delayed',x,B),('extreme',y,A)]:
        print(name,w,'area',w.sum(),'raw/corrected',a@w,'max pair gap',np.ptp(a@w,axis=0))
