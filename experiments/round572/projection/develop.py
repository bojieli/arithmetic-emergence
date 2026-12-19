from estimate import *
import json
c=Project('../dev')
for n in [563,566]:
    folder=Path(f'../../round{n}/compact')
    pairs=json.load(open(folder/'sealed.json'))['cases']
    L,R=[np.array([complex(*pair[k]) for pair in pairs]) for k in ('left','right')]
    x=np.load(folder/'blind.npz')['raw']
    for band in [None,(.125,.3),(.3,.5),(.5,.75),(.75,.9),(.9,1.25),(1.25,1.5),(1.5,1.7),(1.7,2.1),(2.1,2.5),(.5,1.4),(.5,2.5)]:
        vals=[]
        for r in [slice(None),0,1]:
            y=np.array(c.solve(x,band,r))
            vals.append(max(np.max(abs(y[:,0]-L)),np.max(abs(y[:,1]-R))))
        print(n,band,*vals)
