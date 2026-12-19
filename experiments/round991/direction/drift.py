from analyze import *
for q in 'lmp':
    x=np.stack([trend(tag,q)for tag in ['rest','plus','minus']])
    y=np.stack([values(tag,q,1)[0]for tag in ['plus','minus']])
    rel=lambda v:(np.sqrt(1-v*v)-1)*1e6
    for lo,hi in [(480,680),(480,580),(580,680),(450,712)]:
        k=T[lo:hi+1];w=k-k.mean();w/=sum(w*w)
        v=x[:,k]@w
        rate=np.einsum('i,jik->jk',w,y[:,k])
        a,b,c=v
        base=rel(v[1:]-a)
        lab=rel(v[1:])
        ratio=(lab-rel(a))/(1+1.e-6*rel(a))
        # Instantaneous energy ratio, accumulated then linearly regressed as a sensitivity check
        z=rel(np.diff(x[:,k]))
        inst=(z[1:]-z[0])/(1+1.e-6*z[0])
        pred=np.vstack([base,lab,ratio,np.cumsum(inst,1)@w[1:]])
        err=rate[None,:,:]-pred[:,:,None]
        print(q,lo,hi,'speeds',v,'params relative lab ratio instantaneous')
        print('predicted shifts',pred.round(5),'even error',err.mean(1).round(5),'odd residual',((err[:,0]-err[:,1])/2).round(5))
        obs=(rate[0]-rate[1])/2
        print('observed odd',obs.round(5),'implied rest speed',((.5*(base[0]-base[1])-obs)*1.e-6/((b-c)/2)).round(9))
