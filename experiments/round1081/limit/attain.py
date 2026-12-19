from compare import *
from tight import trial
from scipy.optimize import isotonic_regression
def attain(label,w,x,u):
    if 'original' in label:return
    A,R=trial(w,x,12)
    y=u@[1,.046]
    S=np.r_[0,np.cumsum(A-1)]*1e6
    d=y-S
    B=np.r_[0,np.minimum(0,isotonic_regression(d[1:],increasing=False).x)]
    Z=S+B
    dt=1+np.diff(Z)*1.e-6
    f=dt/A
    assert min(f)>0 and max(f)<1+1.e-12
    a=1.e6*(max(A)-1)
    dist=np.sqrt(np.mean((Z-y)**2))
    m=max(d.max(),.5*(d-np.minimum.accumulate(d)).max())
    L=np.minimum.accumulate(np.minimum(0.,d+m))
    assert abs(L[0])<1.e-10 and np.all(1+np.diff(S+L)*1e-6>0)
    assert abs(max(abs(S+L-y))-m)<1.e-7
    print(label,'achievable RMS,sup (separate), min ratio of target to available age',dist,m,min(f))
if __name__=='__main__':
    for case in cases():attain(*case)
