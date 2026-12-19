from localrank import *
def data(B):
    D=matrices(B)
    forced=np.stack([a for t,a in D.items() if len(t)<=1])
    R=fmpz_mat(forced.tolist()).rank()
    U=np.linalg.svd(forced,full_matrices=True)[2][R:].T
    names=np.unique([i for t in D for i in t])
    def design(src):
        result=np.zeros((len(src),len(B)))
        for t,a in D.items():
            if len(t)>=2:result+=np.outer(src[:,t].prod(axis=1),a)
        return result@U
    return names,U,design
rng=np.random.default_rng(4690)
for family in ['edge','ball']:
    names,U,design=data(basis(family))
    patterns=[([j],[s]) for j in names for s in [-1,1]]
    if family=='ball':
        patterns.extend((pair,vals) for pair in combinations(names,2) for vals in product([-1,1],repeat=2))
    src=np.zeros((len(patterns),625))
    for r,(j,v) in enumerate(patterns):src[r,list(j)]=v
    target=rng.normal(size=U.shape[1]);target*=.01/np.linalg.norm(target)
    probe=design(rng.uniform(-.1,.1,(128,625)))
    rms=lambda a:np.mean(a*a)**.5
    print(family,len(patterns),'target RMS',rms(probe@target))
    for amp in [.0625,.25]:
        A=design(amp*src)
        s=np.linalg.svd(A,compute_uv=False)
        print(amp,'condition',s[0]/s[-1],'amp',1/s[-1])
        for noise in [1e-7,1e-5]:
            y=A@target[:,None]+noise*rng.normal(size=(len(A),256))
            err=np.linalg.pinv(A)@y-target[:,None]
            print('noise',noise,'rms l2',rms(np.linalg.norm(err,axis=0)),'ratio',rms(probe@err)/rms(probe@target))
