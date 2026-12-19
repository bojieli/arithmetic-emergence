from anchor import *
def single(m,y,ids,diff=1,low=.7,high=.94,mode=1):
    x=y[:,ids]
    (e,t,d,g,b),ratio=locate(x,m,ids)
    z=np.concatenate([x[...,None]/g,m.obs(d)[t:t+361,ids]],axis=2)
    z=np.diff(z,n=diff,axis=0)
    if high:
        f=np.fft.rfftfreq(len(z))*2*np.pi
        a=np.fft.rfft(z*np.hanning(len(z))[:,None,None],axis=0)[(f>low)&(f<high)]
        z=np.concatenate([a.real,a.imag])
    w=z.reshape(-1,16)
    if mode==1:w-=w[:,[1]]@(np.linalg.lstsq(w[:,[1]],w,rcond=None)[0])
    if mode==2:
        h=np.stack([z[:,:,1],np.gradient(z[:,:,1],axis=0)],axis=-1).reshape(len(w),2)
        w-=h@np.linalg.lstsq(h,w,rcond=None)[0]
    def cost(p):return (w[:,1:]@feat(p)-w[:,0])*1e7
    best=min((least_squares(cost,p,max_nfev=60) for p in [np.zeros(4),np.clip(b[[1,2,9,10]]/g,-1,1),np.array([0.,0.,.5,-.5])]),key=lambda x:x.cost)
    a,h=complex(*best.x[:2]),complex(*best.x[2:])
    c=m.weights(d)@m.F
    rate=c@even(a,h)[:5]
    return d,a-h,a+h,rate-c[0],rate,t+400,g,ratio
if __name__=='__main__':
 p,y=known();ds=tuple(d for d in [260,270,280,290] if Path(f'../cpu{d}/template15_0.npz').exists())
 print(ds)
 for prior in [False,True]:
    m=Response(ds)
    if prior:m.correct(p[:15],y[...,:15],2)
    for ids in [[0],[0,2],[0,3],[1]]:
        for deg,lo,hi,mode in [(0,.7,.94,1),(2,.68,.94,0),(1,.4,1.5,1),(1,.4,1.5,0),(1,.4,0,0)]:
            v=[]
            for i in range(15,20):
                item=p[i];t=(i*29+17)%121;src=y[t:t+361,:,i]
                D,L,R,b,r,T,g,q=single(m,src,ids,deg,lo,hi,mode)
                l,h=[complex(*item[k]) for k in ('left','right')]
                err=max(abs(l-L),abs(h-R))
                if ids==[1]:err=min(err,max(abs(l-R),abs(h-L)))
                v.append(err)
            print(prior,ids,deg,lo,hi,mode,*np.round(v,4))
