from match import *
def locate(x,m,ids):
    # grid of cheap correlation to locate phase, profile remaining distance for 6 starts
    bank=np.lib.stride_tricks.sliding_window_view(m.T[:,:,ids,:],len(x),axis=1).transpose(1,0,4,2,3).reshape(121,len(m.ds),-1,15)
    Y=x.ravel()
    d=np.linspace(255,295,81)
    W=np.stack([m.weights(v) for v in d])
    V=bank[:,:,:,0]
    proj=(V@Y)@W.T
    norms=np.sqrt(np.einsum('id,tdk,ik->ti',W,V@V.transpose(0,2,1),W))
    score=proj/norms
    rank=np.argsort(-score.max(axis=1))[:6]
    opts=[]
    for t in rank:
        H=bank[t]
        def fun(q):
            Z=np.einsum('i,ijk->jk',m.weights(q),H)
            coef=np.linalg.lstsq(Z,Y,rcond=1e-9)[0]
            return np.linalg.norm(Z@coef-Y),coef
        q=minimize_scalar(lambda q:fun(q)[0],bounds=(250.,305.),method='bounded').x
        e,b=fun(q)
        opts.append((e,t,q,b[0],b))
    opts.sort(key=lambda q:q[0])
    return opts[0],opts[1][0]/opts[0][0]
def infer(m,y,ids,deg,vary):
    x=y[:,ids]
    (e,t,d,g,b),ratio=locate(x,m,ids)
    if len(ids)==4:
        # use two zero-background differences, no central carrier
        H=np.array([[-.5,0,.5,0],[.5,0,.5,-1.]])
    else:H=np.eye(len(ids))
    v=np.diff(x@H.T,n=deg,axis=0).ravel()
    A=np.diff(np.einsum('ij,tjk->tik',H,m.obs(d)[t:t+361,ids]),n=deg,axis=0).reshape(len(v),15)
    terms=[A[:,0]]
    if vary:terms+=[np.gradient(A[:,0].reshape(-1,len(H)),axis=0).ravel()]
    C=np.column_stack(terms)
    q,r=np.linalg.qr(C)
    def rem(z):return z-q@(q.T@z)
    J=rem(A);u0=rem(v/g)
    def res(p):return (J@feat(p)-u0)*1e7
    starts=[np.zeros(4),np.clip(b[[1,2,9,10]]/g,-1,1)]
    if ids==[1]: starts+=[[0.,0.,.4,.1],[.3,.3,.2,-.5]]
    z=min((least_squares(res,v,bounds=(-1.1,1.1),max_nfev=50) for v in starts),key=lambda q:q.cost)
    a,h=complex(*z.x[:2]),complex(*z.x[2:])
    c=m.weights(d)@m.F
    rate=c@even(a,h)[:5]
    return d,a-h,a+h,rate-c[0],rate,t+400,g,ratio
if __name__=='__main__':
 p,y=known();ds=tuple(d for d in [260,270,280,290] if Path(f'../cpu{d}/template15_0.npz').exists())
 print(ds)
 for prior in [False,True]:
    m=Response(ds)
    if prior:m.correct(p[:15],y[...,:15],2)
    for ids in [[0],[0,2],[1],[0,1,2,3]]:
        for deg in (1,2,3):
            v=[]
            for i in range(15,20):
                item=p[i];t=(i*29+17)%121;src=y[t:t+361,:,i]
                D,L,R,b,r,T,g,q=infer(m,src,ids,deg,True)
                l,h=[complex(*item[k]) for k in ('left','right')]
                err=max(abs(l-L),abs(h-R))
                if ids==[1]:err=min(err,max(abs(l-R),abs(h-L)))
                v.append([D-item['distance'],T-t-400,g-1,err])
            print(prior,ids,deg,abs(np.array(v)).max(0))
