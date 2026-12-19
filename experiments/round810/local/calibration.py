from extension import *
def phase(x):
    idx=np.arange(1,len(x))[:,None]+np.arange(-15,1)
    steps=delta(np.where((idx>=0)[:,:,None],x[idx.clip(min=0)],0.),'unit',idx>=0)
    return np.r_[0.,np.cumsum(steps)]
def allread(x):
    return np.column_stack([ticks(x)[:,:2],phase(x)])
rng=np.random.default_rng(810)
perm=rng.permutation(125)
gains=rng.normal(size=125)
ts=masks(5,rng)[:10]
res={k:[]for k in ['invariant','varying_gain','fixed05','fixed50']}
for f,tag in files().items():
    x=load(f)
    for t in ts:
        a=x[t];p=allread(a)
        q=a[:,perm]+rng.normal(size=(len(a),1))
        gain=np.exp(rng.normal(size=(len(a),1)))
        for k,arr in zip(res,[q,q*gain,a*np.exp(.05*gains),a*np.exp(.5*gains)]):
            r=allread(arr)
            res[k].append(np.stack([np.max(abs(r-p),axis=0),np.max(abs(r-read(f,24)[0][t,None]),axis=0)]))
for k,z in res.items():
    delta,drift=np.array(z).transpose(1,0,2)
    print(k,'max change',delta.max(axis=0),'max drift',drift.max(axis=0),'slips',np.sum(drift>=np.pi,axis=0))
