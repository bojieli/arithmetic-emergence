from floquet import *
def allgraph(pump,amp,n=160):
 T,f=orbit(pump,amp)
 x=f(grid(n,T))
 print('pump amplitude period E',pump,amp,T,potential(x[0]))
 qv=np.r_[1e-5,1e-4,.001,.0025,.005,.01,.02,.04,.08,.16,.32,.64]
 data=[]
 for mu in levels()[0]:
    for P in [O,E]:
        d=P.shape[1]
        c=np.array([[1,.8,1.2],[1,1.2,.8],[1,1,1]])[:,-d:]**2
        H=hess(x,mu,P)
        Y=mono(H,T,np.repeat(qv,3),np.tile(c,(len(qv),1)))
        growth=np.log(abs(np.linalg.eigvals(Y)).max(axis=1))/T
        for k,g in enumerate(growth):
            data.append([qv[k//3],mu,d,k%3,g])
        if d==3 and mu==0:
            H=H[:,1:,1:]
            d=2
        Y=mono(H,T,np.zeros(1),np.zeros((1,d)))
        g=np.log(abs(np.linalg.eigvals(Y)).max())/T
        data.append([0,mu,P.shape[1],-1,g])
 a=np.array(data)
 print('q=0 peak q mu d speedcode growth',a[a[:,0]==0][np.argmax(a[a[:,0]==0,4])])
 print('q>0 peak per speed')
 for j in range(3):
    b=a[a[:,3]==j]
    print(b[np.argmax(b[:,4])])
 return a
def free(j,amp):
 T,f=orbit(j,amp)
 ts=np.arange(0,4.1,.25)*T
 def evolve(t,y):return np.r_[y[5:],-force(y[:5])]
 x=solve_ivp(evolve,[0,4*T],np.r_[f(0),np.zeros(5)],rtol=1e-12,atol=1e-14,t_eval=ts,method='DOP853').y[:5].T
 print('unpinned j amp mean at 0,1,2,4, lowest site',j,amp,x.mean(axis=1)[::4][[0,1,2,4]],x.min())
if __name__=='__main__':
 for j in [1,2]:
    for amp in [.01,.03,.06,.1]:
        a=allgraph(j,amp,160)
        free(j,amp)
        if amp==.06:
            b=allgraph(j,amp,320)
            print('refined max change for rates >1e-5',max(abs((b-a)[b[:,4]>1e-5,4])))
