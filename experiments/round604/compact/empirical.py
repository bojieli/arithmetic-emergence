from anchor import *
# Preserve exact parity by symmetrizing mirrored launches. Correct the fixed and linear waveform coefficients.
def update(m,p,y,degree=1,intercept=2):
    rows=[];errors=[]
    for i,h in enumerate(p):
        d=h['distance'];x=(d-275)/15
        z=params(h)
        residual=y[...,i]-m.obs(d)@feat(z)
        for parity in (1,-1):
            v=z.copy();v[2:]*=parity
            rows.append(np.r_[x**np.arange(intercept+1),np.kron(x**np.arange(degree+1),v)])
            errors.append(residual if parity==1 else residual[:,[2,1,0,3]])
    rows=np.array(rows)
    fit=np.linalg.lstsq(rows,np.array(errors).reshape(len(rows),-1),rcond=None)[0].reshape(rows.shape[1],481,4)
    for j,d in enumerate(m.ds):
        x=(d-275)/15
        m.T[j,:,:,0]+=np.einsum('i,ijk->jk',x**np.arange(intercept+1),fit[:intercept+1])
        m.T[j][:,:,[1,2,9,10]]+=np.einsum('i,icjk->jkc',x**np.arange(degree+1),fit[intercept+1:].reshape(degree+1,4,481,4))
if __name__=='__main__':
 p,y=known();ds=tuple(d for d in [260,270,280,290] if Path(f'../cpu{d}/template15_0.npz').exists())
 print(ds)
 for degree in [-1,0,1]:
    m=Response(ds)
    if degree>=0:update(m,p[:15],y[...,:15],degree)
    else:m.correct(p[:15],y[...,:15],2)
    for ids in [[0],[0,2],[0,3],[1],[0,1,2,3]]:
        res=[]
        for i in range(15,20):
            item=p[i];t=(i*29+17)%121;src=y[t:t+361,:,i]
            D,L,R,b,r,T,g,q=infer(m,src,ids,1,True)
            l,h=[complex(*item[k]) for k in ('left','right')]
            err=max(abs(l-L),abs(h-R))
            if ids==[1]:err=min(err,max(abs(l-R),abs(h-L)))
            res.append(err)
        print(degree,ids,*np.round(res,5))
