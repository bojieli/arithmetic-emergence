from events import *
def offsetsteps(blocks):
    count=(np.sum(blocks*blocks,axis=2)>0)
    center=np.sum(blocks,axis=1)/count.sum(axis=1)[:,None]
    X=(blocks-center[:,None,:])*count[:,:,None]
    _,_,V=np.linalg.svd(X,full_matrices=False)
    B=V[:,:2].transpose(0,2,1)
    y=blocks[:,-2:]@B
    a=angle(y[:,0],y[:,1])
    shift=center-(np.matmul(center[:,None,:],B)@B.transpose(0,2,1))[:,0]
    z=blocks[:,-2:]-shift[:,None,:]
    b=angle(z[:,0],z[:,1])
    return np.column_stack([a,b])
def post(f,tag,masks):
    z=traces(f)[0];p=read(f,24)[0]
    b=[]
    for t in masks:
        t=t[t<=200]
        m=np.arange(1,len(t))[:,None]+np.arange(-7,1)
        b.append(np.where(m>=0,t[np.maximum(0,m)],-1))
    u,idx=np.unique(np.concatenate(b),axis=0,return_inverse=True)
    y=offsetsteps(np.where((u>=0)[:,:,None],z[u],0.))
    y[(u>=0).sum(axis=1)<3]=angle(z[u[(u>=0).sum(axis=1)<3,-2]],z[u[(u>=0).sum(axis=1)<3,-1]])[:,None]
    steps=y[idx.ravel()]
    drift=[]
    j=0
    for a in b:
        drift.append(np.max(abs(np.cumsum(steps[j:j+len(a)],axis=0)-p[a[:,-1],None]),axis=0))
        j+=len(a)
    return np.array(drift)
if __name__=='__main__':
    rng=np.random.default_rng(804)
    for g in [5,1,7]:
        ts=masks(g,rng)
        drift=np.stack([post(f,tag,ts)for f,tag in files().items()])
        print(g,'plane and recentered sphere',drift.max((0,1)),(drift>=.25).sum((0,1)))
        if g==5:
            for t,d in zip(files().values(),drift):
                print(t,d.max(0))
