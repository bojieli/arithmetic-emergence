import core as c
from core import np,sys,s
def run(mode,h,R,N,tag):
    p=np.load('l.37-4_1.npz')
    r=(np.arange(round(R/h))+.5)*h
    X=np.array([[np.interp(r,p['r'],p['X'][:,k,j],right=(1. if j==0 else 0.)) for k in range(5)] for j in range(8)]).T
    c.mode=mode;c.mu=s.MU;c.nq=12
    X=np.pad(X,((0,0),(0,0),(0,2*N-8)))
    w=.37;step=.005;prev=None
    while w>=.32999:
        guess=X if prev is None else X+(X-prev)*(w-a)/(a-last)
        Y=c.solve(guess,w,r,h)
        if Y is None:
            step/=2
            if w==.37 or step<.0001:break
            w=round(a-step,9);continue
        if w<.37:prev=X;last=a
        X=Y;a=w
        np.savez_compressed(tag+f'_{w}.npz',X=X,r=r,w=w)
        if w<=.33:break
        w=max(.33,round(a-step,9))
if __name__=='__main__':
    run(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
