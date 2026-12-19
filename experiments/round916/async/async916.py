import sys
sys.path.insert(0,'../../round914/causal')
from compare914 import *
def grid(name,rng):
    if name=='odd':return [np.r_[0,t[1::2]]]+[t[::2]]*4
    if name=='even':return [t[::2]]+[np.r_[0,t[1::2]]]*4
    n=2 if name=='block2' else 5
    h=t[1:].reshape(-1,n)
    if name.startswith('block'):h=rng.permuted(h,axis=1)
    return [np.r_[0,h[:,i]]for i in range(n)]+([np.r_[0,h[:,1]]]*3 if n==2 else [])
def signals(ids,style='charged'):
    return [np.array([detector(y[i,0],style) for k in 'lm' for y in [samples('isolated',k),raw(j,k)[0]]]) for j,i in enumerate(ids)]
def interp(x,y,q,n):
    j=np.searchsorted(x,q,side='right')
    ix=j[:,None]+np.arange(-n//2,n//2)
    ok=(ix[:,0]>=0)&(ix[:,-1]<len(x))&(np.diff(x).min()>0)
    ix=ix[ok];xi=x[ix];yi=y[ix];out=np.full(len(q),np.nan)
    num=q[ok,None]-xi
    den=xi[:,:,None]-xi[:,None,:]
    k=np.arange(n);den[:,k,k]=1
    weights=num[:,None,:]/den;weights[:,k,k]=1
    out[ok]=np.sum(np.prod(weights,axis=2)*yi,axis=1)
    return out
def pair(p,r,n=4,mode='lag'):
    # Report once for each isolated-W reading of shift zero
    w,a,m,b=p;v,c,l,d=r
    if mode in ['W4','W8d3']:
        delay=0 if mode=='W4' else -3
        return interp(v,analyze(r,delay)[0],w,n)-analyze(p,delay)[0]
    if mode=='raw':
        c0=interp(v,c,w,n);d0=interp(v,d,w,n)
    else:
        c0=w+interp(v,c-v,w,n);d0=m+interp(v,d-l,w,n)
    if mode=='single':X,Y=m,w
    else:
        X=np.r_[m,l[1:]];Y=np.r_[w,v[1:]]
        order=np.argsort(X);X=X[order];Y=Y[order]
    return interp(X,Y,d0,n)-interp(X,Y,b,n)-(c0-a)
def rates0(x,y,ids):
    s=[]
    for i,j in [(0,100),(100,200),(200,280)]:
        mask=(ids>=tau[i])&(ids<=tau[j])&np.isfinite(y)
        s.append(np.polyfit(x[mask],y[mask],1)[0] if sum(mask)>=5 else np.nan)
    return s
def scores(z,p,ids,targets):
    out={}
    for tag,x,k in [('time',ids,scale),('phase',p[0],1e6)]:
        a=np.ravel([rates0(x,k*y,ids)for y in z])
        f,r=targets
        rms=np.mean((a-f)**2)**.5
        corr=np.corrcoef(a,f)[0,1]
        out.update({tag:rms,tag+'R':corr,tag+'OK':int(rms<1 and corr>.8),tag+'R36':np.mean((a-r)**2)**.5})
    return out
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    rng=np.random.default_rng(916)
    out=[]
    for name in ['odd','even','five','block2','block5']:
        for j in range(30 if name.startswith('block') else 1):
            ids=grid(name,rng)
            assert all(len(np.intersect1d(ids[0],i))==1 for i in ids[1:])
            p=signals(ids)
            bad=sum(np.any(np.diff(y[[0,2]],axis=1)<=0) for y in p)
            for n,mode in [(4,'W4'),(4,'W8d3'),(4,'raw'),(4,'single'),(2,'lag'),(4,'lag'),(8,'lag')]:
                if bad:continue
                z=[pair(p[0],q,n,mode)for q in p[1:]]
                out.append(dict(name=name,j=j,mode=mode,n=n,**scores(z,p[0],ids[0],targets)))
        for n,mode in [(4,'W4'),(4,'W8d3'),(4,'raw'),(4,'single'),(2,'lag'),(4,'lag'),(8,'lag')]:
            sub=[q for q in out if (q['name'],q['mode'],q['n'])==(name,mode,n)]
            if sub:
                print(name,n,mode,len(sub),sum(q['timeOK']for q in sub),np.round(np.median([[q[k]for k in ['time','timeR','phase','phaseR','timeR36']]for q in sub],axis=0),4))
            else:print(name,'aliased');break
    store('initial.csv',out)
if __name__=='__main__':main()
