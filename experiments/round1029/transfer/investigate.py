import sys
sys.path.insert(0,'../../round1028/asymmetric')
from fitrate import *
from run import features as shape,phase,mode
def info(a):
    p=phase(a);w=(p[-1]-p[0])/(len(p)-1)
    v=shape(a)[:,1:]
    r=1+a.mean(1)
    return np.r_[w,np.mean(r),np.mean(v,0),np.std(v,0),np.ptp(v,0)]
def rest(q):return np.load(f'../../round1002/restore/loaded_{q}_0.0625.npz')['0.0']
if __name__=='__main__':
    for q in 'lmp':
        a=rest(q);print(q,info(a))
        for key,x,*_ in train(q):
            if key in ['loaded','stripped']:print(key,info(x))
