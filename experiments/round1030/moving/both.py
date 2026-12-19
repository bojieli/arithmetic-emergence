from diagnose import *
for q in 'lmp':
    X=[]
    for i,(key,a,p,m) in enumerate(train(q)):
        for x in [p,m]:
            for schedule in ["dense","random"]:
                ix=indices(len(x),schedule,120+i+31*"lmp".index(q))
                y,z=local(x[ix],ref(a))
                X.append(regressors(y,z,3))
    X=np.vstack(X)
    scale=np.sqrt((X**2).mean(0))
    J=np.linalg.inv((X/scale).T@(X/scale)/len(X)+np.eye(54)*1e-6)
    def distance(H):return np.sqrt(np.maximum(0,((H/scale@J)*(H/scale)).sum(1)))
    d=distance(X)
    print(q,'train rms,max',np.mean(d*d)**.5,d.max())
    for n in [945,969]+([990] if q=='p' else []):
        a,_=get((863 if q=='p' else 860) if n==945 else n,q,'isolated' if n==945 else 'rest',1)
        Z=[]
        for tag in (['high'] if n==945 else ['plus','minus']):
            y,z=local(get(n,q,tag,1)[0][:681],ref(a))
            Z.append(regressors(y,z,3)[480:])
        Z=np.vstack(Z)
        dist=distance(Z)
        print(q,n,'rms,max,fraction over train max, peak feature ratios',np.mean(dist*dist)**.5,dist.max(),np.mean(dist>d.max()),(abs(Z[:,:6]).max(0)/abs(X[:,:6]).max(0)).round(4))
