import os
import core as c
from core import np,sys,s
def run(mode,w,h,R,N,tag):
    p=np.load(os.environ.get('R466','../r466')+f'/{"strong" if w<.393 else "fine"}_{w}_4.npz')
    r=(np.arange(round(R/h))+.5)*h
    X=np.array([[np.interp(r,p['r'],p['X'][:,k,j]) for k in range(5)] for j in range(2*N)]).T
    c.mode=mode
    f=0.;step=.125
    prev=None
    while f<=1:
        c.mu=s.MU*f
        guess=X if prev is None else X+(X-prev)*(f-a)/(a-last)
        Y=c.solve(guess,w,r,h)
        if Y is None or abs(Y[:,:,1]-X[:,:,1]).max()>.4*abs(X[:,:,1]).max():
            step/=2
            if f==0 or step<.003:break
            f=a+step;continue
        if f>0:prev=X;last=a
        X=Y;a=f
        np.savez_compressed(tag+'_last.npz',X=X,r=r,w=w,f=f)
        if round(f*4,6)%1==0:np.savez_compressed(tag+f'_{f}.npz',X=X,r=r,w=w,f=f)
        if f>=1:break
        f=min(1,a+step)
if __name__=='__main__':
    run(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
