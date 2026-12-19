from local import *
def shortlist(y,baseline,k=5):
    bank=np.lib.stride_tricks.sliding_window_view(baseline,len(y),axis=0).transpose(0,2,1).reshape(-1,y.size)
    score=(bank@y.ravel())/np.linalg.norm(bank,axis=1)
    return np.argsort(-score)[:k]
def solve(model,y,ids,proj=0):
    basis=model.obs(275)[:,ids,0]
    x=y[:,ids]
    from match import shortlist2
    t0,d0,g0=shortlist2(x,model,ids)
    cand=[t0]
    def align(t):
        bank=model.T[:,t:t+len(x),ids,:]
        z=x.ravel()
        def measure(d):
            m=np.einsum('i,ijkl->jkl',model.weights(d),bank).reshape(-1,15)
            coef=np.linalg.lstsq(m,z,rcond=1e-10)[0]
            return np.linalg.norm(m@coef-z),coef
        opt=minimize_scalar(lambda d:measure(d)[0],method='bounded',bounds=(250.,305.))
        loss,c=measure(opt.x)
        return loss,t,opt.x,c
    opts=sorted(align(t) for t in cand)
    err,t,d,c=opts[0];d=d0;c[0]=g0
    T=model.T[:,t:t+len(x),ids,:].reshape(len(model.ds),-1,15)
    Q,R=np.linalg.qr(np.column_stack(T),mode='reduced')
    Y=Q.T@x.ravel()
    M=R.reshape(len(Y),len(model.ds),15).transpose(1,0,2)
    def obj(p):
        w=model.weights(p[0])
        J=np.einsum('i,ijk->jk',w,M)
        return (J@feat(p[2:])*p[1]-Y)*1e7
    estimates=[]
    for init in [np.zeros(4),np.clip(c[[1,2,9,10]]/c[0],-1,1),[0,0,.5,0]]:
        q=least_squares(obj,np.r_[d,c[0],init],bounds=(np.r_[d-1,.7,[-1.1]*4],np.r_[d+1,1.3,[1.1]*4]),max_nfev=60)
        estimates.append((q.cost,q.x))
    cost,p=min(estimates,key=lambda s:s[0])
    D,g=p[:2];u,v=complex(*p[2:4]),complex(*p[4:6])
    rate=model.weights(D)@model.F
    z=rate@even(u,v)[:5]
    return D,u-v,u+v,z-rate[0],z,t+400,g,d0,cost,d,c[0]
if __name__=='__main__':
    cases,y=known()
    model=Response()
    model.correct(cases,y,3)
    for tag,ids in [('all',[0,1,2,3]),('three',[0,2,3]),('axial',[0,2]),('pair',[0,1]),('single',[0]),('center',[1])]:
        x=np.load('blind.npz')['raw']
        for i in range(5):
            print(tag,i,*solve(model,x[...,i],ids),flush=True)
