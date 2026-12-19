from estimate import *
import json
models={D:Project(path) for D,path in folders.items()}
for n,D in [(563,260),(566,260),(572,290)]:
    folder=Path(f'../../round{n}/compact')
    pairs=json.load(open(folder/'sealed.json'))['cases']
    L,R=[np.array([complex(*pair[k]) for pair in pairs]) for k in ('left','right')]
    x=np.load(folder/'blind.npz')['raw']
    for nm,kw in variants.items():
        out=list(estimate(x,models,**kw))
        errors=np.array([max(abs(v[1]-l),abs(v[2]-r)) for v,l,r in zip(out,L,R)])
        print(n,nm,'hits',sum(v[0]==D for v in out),'max amplitude error',errors.max(),'min ratio',min(v[-1]/v[-2] for v in out))
