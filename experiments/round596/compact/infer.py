from fit import *
p4=interpolate([0,1,2,3])
def crop(q,t):
    E,O,C=p4(q)
    return E[t:t+361],O[t:t+361],C
def align(data):
    A,X=affine(p4(275))
    basis=np.concatenate((A[...,None],X),axis=-1)
    Y=data.reshape(-1,5)
    chi=[]
    for t in range(121):
        q,r=np.linalg.qr(basis[t:t+361].reshape(-1,9))
        chi.append(np.linalg.norm(Y-q@(q.T@Y),axis=0))
    return np.array(chi)
def residual(y,t,q,mode):
    b,x=affine(crop(q,t))
    r=representation(y,mode).ravel()
    A=representation(np.concatenate((b[...,None],x),axis=-1),mode).reshape(-1,9)
    coef=np.linalg.lstsq(A,r,rcond=None)[0]
    return np.linalg.norm(r-A@coef)/np.sqrt(len(r)),coef[0]
def infer(data):
    times=align(data)
    for i in range(5):
        obs=data[...,i]
        best=np.argsort(times[:,i])[:5]
        def solve(t,m):
            opt=minimize_scalar(lambda q:residual(obs,t,q,m)[0],method='bounded',bounds=(250.,305.))
            return opt.fun,t,opt.x,residual(obs,t,opt.x,m)[1]
        for mode in ['direct','slope']:
            opts=sorted(solve(t,mode) for t in best)
            loss,t,q,g=opts[0]
            for j,(lo,hi) in enumerate([(.68,.92),(.75,.9)]):
                a,b,bias,y,norm,smin=fit(obs/g,*crop(q,t),lo,hi,slice(None),False)
                yield ['compact_'+mode+str(j),i,q,a,b,bias,y,t+400,g,loss,opts[1][0],norm,smin]
if __name__=='__main__':
    for row in infer(np.load('blind.npz')['raw']):print(*row)
