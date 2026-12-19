from patch import *
steps=(P>0).astype(np.int64)
z=[np.eye(N,dtype=np.int64)]
for j in range(6):z.append(steps@z[-1])
assert z[-1].min()>0
print('six-step path multiplicity',z[-1].min(),z[-1].max())
for j in range(1,7):print(j,'fraction missing',(z[j]==0).mean())
# deterministic adjacency correction test. Independent random tie-breaks per bridge step.
def mend(x,m,start,rng):
    a=x.shape[-1]
    y=np.roll(x,-start,axis=-1).reshape(-1,a//m,m).copy()
    src=y[:,:,m-3]
    endpoint=np.roll(y[:,:,3],-1,axis=1)
    for i in range(5):
        trial=idx[:,src]
        w=z[5-i][trial,endpoint].cumsum(0)
        assert w[-1].min()>0
        k=(w<rng.random(src.shape)*w[-1]).sum(0)
        src=np.take_along_axis(trial,k[None],axis=0)[0]
        if m-2+i<m:y[:,:,m-2+i]=src
        else:y[:,:,i-2]=np.roll(src,1,axis=1)
    y=np.roll(y.reshape(x.shape),start,axis=-1)
    assert np.all((idx[:,y]==np.roll(y,-1,axis=-1)).any(axis=0))
    return y
for m in [8,16]:
    for mode,x,_ in generate(32,m,0):
        d=[];rng=np.random.default_rng([921,m])
        p=[]
        for i,r in enumerate(x):
            v=np.moveaxis(r,2-i,-1)
            bad=(idx[:,v]!=np.roll(v,-1,axis=-1)).all(0)
            edge=np.unique(np.where(bad)[-1]%m)
            assert len(edge)==1
            a=mend(v,m,(edge[0]+1)%m,rng)
            d.append((a!=v).mean())
            p.append(np.moveaxis(a,-1,2-i))
        print(m,mode,'defect-free recomputed fraction and K34/84',np.mean(d),*[np.trace(solve(np.array(p),j))/3 for j in [34,84]],flush=True)
