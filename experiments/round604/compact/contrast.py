from match import *
def contrast(model,y,ids,deg=0):
    x=y[:,ids]
    t,D,g=shortlist2(x,model,ids)
    select=[0,2,3] if 1 in ids else ids
    if len(select)==3:
        H=np.array([[-.5,.5,0],[.5,.5,-1]])
    else:H=np.eye(len(select))
    def transform(x):
        return np.diff(np.einsum('ij,tjk->tik',H,x),n=deg,axis=0).reshape(-1,x.shape[-1])
    A=transform(model.obs(D)[t:t+361,select])
    b=transform(y[:,select,None]/g).ravel()
    def residual(p):
        return (A@feat(p)-b)*1e7
    q=least_squares(residual,np.zeros(4))
    u,v=complex(*q.x[:2]),complex(*q.x[2:])
    c=model.weights(D)@model.F
    rate=c@even(u,v)[:5]
    return D,u-v,u+v,rate-c[0],rate,t+400,g,q.cost
if __name__=='__main__':
 cases,y=known()
 ds=tuple(d for d in [260,270,280,290] if Path(f'../cpu{d}/template15_0.npz').exists())
 print(ds)
 for calibrated in [False,True]:
    model=Response(ds)
    if calibrated:model.correct(cases[:15],y[...,:15],2)
    for deg in range(4):
        res=[]
        for i in range(15,20):
            for t in [0,60,120]:
                D,L,R,b,Y,T,g,cost=contrast(model,y[t:t+361,:,i],[0,1,2,3],deg)
                c=cases[i];l,r=[complex(*c[k]) for k in ('left','right')]
                res.append([T-400-t,D-cases[i]['distance'],g-1,max(abs(L-l),abs(R-r))])
        print(calibrated,deg,'err',abs(np.array(res)).max(0),'med',np.median(abs(np.array(res)),axis=0))
