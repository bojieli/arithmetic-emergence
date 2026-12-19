from floquet import *
def diagnostics(pump,amp,mu,P,n=480,eps=1e-5):
    if amp==0:
        T,_=orbit(pump,.001)
        f=lambda u:np.ones((len(u),5))
    else:T,f=orbit(pump,amp)
    H=hess(f(grid(n,T)),mu,P)
    d=P.shape[1]
    S=np.array([[1,.8,1.2],[1,1.2,.8],[1,1,1]])[:,-d:]**2
    Y=mono(H,T,np.array([0,eps,eps,eps,-eps,-eps,-eps]),np.vstack([S[0],S,S]))
    w,g,ix,U=eig(Y,P,mu,T)
    rate=(w[1:4]**2-w[4:]**2)/(2*eps)
    delta=lambda A:np.abs(np.sqrt(np.where(A[:, -1]>0,A[:, -1],np.nan))-np.sqrt(np.where(A[:, -2]>0,A[:, -2],np.nan)))
    small=mono(H,T,np.full(3,1e-3),S)
    ws,gs,_,_=eig(small,P,mu,T)
    fd=(ws**2-w[0]**2)/1e-3
    return rate,delta(rate),delta(rate/rate[2]),g.max(),delta(fd),gs.max()
if __name__=='__main__':
 mu=levels()[0][1]
 for j in (1,2):
    for P in (O,E):
        print('pump parity dimension',j,P.shape[1])
        for amp in (0,.001,.003,.01,.03,.06,.10,.15):
            r,d,e,g,h,gs=diagnostics(j,amp,mu,P)
            T,f=orbit(j,max(amp,.001));en=potential(f(0)) if amp>0 else 0.
            print('amp E growth',amp,'%.4g %.2g %.2g'%(en,g,gs),'raw',d.round(7),'corrected',e.round(7),'at q=.001',h.round(7))
        for n in [240,480,960]:
            a,b,w,g,err,c=slopes(j,.06,mu,P,n)
            print('grid',n,'max discrepancy',err,abs(b-c).max(),'raw scales',a.sum(axis=1))
            if n==960: print('weights',b)
