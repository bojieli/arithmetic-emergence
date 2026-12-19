from prior import *
m=Model()
n=corrected(m)
rng=np.random.default_rng(6041)
x=np.load('../compact/blind.npz')['raw']
for kind,dev in [('noise',1e-8),('noise',1e-7),('noise',1e-6),('scale',.00001),('scale',.0001),('scale',.001)]:
    z=x+rng.normal(size=x.shape)*dev if kind=='noise' else x*(1+dev*np.eye(4)[2][None,:,None])
    for model,tag,M,j in [(m,'three',P[:2],4),(n,'priorthree1',P[:2],1),(n,'priorsinglePhase',subsets['single'],1)]:
        for i in range(5):
            data=z[...,i]
            t,D,g,margin=profile(model,data,M)
            v=adaptive(model,data,M,t,D,g,0,1) if tag=='priorsinglePhase' else model.inputs(model.context(data,M,t,j),D,g,1)
            print(kind+str(dev)+tag,i,D,*v,400+t,g,margin)
