from recover import *
def shortlist2(y,model,ids):
    # Profile distance on the zero-input wave for each timestamp
    bank=np.lib.stride_tricks.sliding_window_view(model.T[:,:,ids,0],len(y),axis=1).transpose(1,0,3,2).reshape(121,len(model.ds),-1)
    Y=y.ravel()
    d=np.linspace(255,295,801)
    W=np.stack([model.weights(v) for v in d])
    proj=(bank@Y)@W.T
    norms=np.sqrt(np.einsum('id,tdk,ik->ti',W,bank@bank.transpose(0,2,1),W))
    score=proj/norms
    rank=np.argsort(-score.max(axis=1))
    k=score.argmax(axis=1)
    t=rank[0]
    def fun(q):
        z=model.weights(q)@bank[t]
        g=z@Y/(z@z)
        return np.linalg.norm(z*g-Y),g
    q=minimize_scalar(lambda d:fun(d)[0],method='bounded',bounds=(250,305)).x
    return t,q,fun(q)[1]
if __name__=='__main__':
 cases,y=known()
 ds=tuple(d for d in [260,270,280,290] if Path(f'../cpu{d}/template15_0.npz').exists())
 print(ds)
 for calibrated in [False,True]:
    model=Response(ds)
    if calibrated:model.correct(cases[:15],y[...,:15],2)
    for ids in [[0,1,2,3],[0,2,3],[0,2],[0],[1],[3]]:
        res=[]
        for i in range(15,20):
            for t in [0,60,120]:
                T,D,g=shortlist2(y[t:t+361,ids,i],model,ids)
                res.append([T-t,D-cases[i]['distance'],g-1])
        print(calibrated,ids,'err',abs(np.array(res)).max(0))
