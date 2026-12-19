from separation import *
def separators(models,**kw):
    coords={D:subspace(m,**kw) for D,m in models.items()}
    for a,b in combinations(coords,2):
        xa,A=coords[a]
        xb,B=coords[b]
        d=xb-xa
        Y=np.column_stack([A,B])
        delta=d-Y@np.linalg.lstsq(Y,d,rcond=None)[0]
        gap=np.linalg.norm(delta)
        v=delta/gap
        assert np.max(abs(v@Y))<1e-13
        yield a,b,v,(xa+xb)/2,gap
def classifier(models,x,**kw):
    r=kw.get('r',slice(None));t=kw.get('t',slice(None))
    data=np.diff(x[t,r],axis=0).reshape(-1,x.shape[-1])
    n=np.sqrt(data.shape[0])
    votes={D:[] for D in models}
    for a,b,v,mid,gap in separators(models,**kw):
        margin=v@(data-mid[:,None])/n
        votes[b].append(margin);votes[a].append(-margin)
    for i in range(x.shape[-1]):
        rows=[(D,min(m[i] for m in vals)) for D,vals in votes.items()]
        D,m=max(rows,key=lambda z:z[1])
        yield D if m>0 else -1,m
if __name__=='__main__':
    x=np.load('../compact/blind.npz')['raw']
    models={D:Project(path) for D,path in folders.items()}
    for nm in ['primary','r20','r40','short']:
        for i,(D,m) in enumerate(classifier(models,x,**variants[nm])):
            print(nm,i,D,m)
