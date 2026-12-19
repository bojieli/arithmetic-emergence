from score import *
from scipy.special import ndtr
x=load('main')
rng=np.random.default_rng(431)
a=np.array([score(y)for y in x])
b=np.array([test(z[24:],fit(x[np.arange(48)%8<4,:24]))for z in x])
N=20000
ix=rng.integers(32,size=(N,32))
for name,u in [('individual',a),('pooled',b)]:
    dif=u[32:40].mean(0)-u[8:16].mean(0)
    print(name,'cycle minus tour',dif.mean(),'bootstrap launch quantile',*np.quantile(dif[ix].mean(1),[.025,.975]),'scenario wins',sum(dif>0))
    print('heldout IDs',u[36:40].mean(),u[12:16].mean())
for fam in range(6):
    z=x[8*fam:8*fam+8]
    q=z[:,24:]
    effect=q.mean(2)
    interaction=(q*Y[None,None,:,None]).mean(2)
    nuis=np.sqrt(np.sum((effect-effect.mean(1,keepdims=True))**2,axis=-1)).mean()
    u=fit(z[:4,:24])
    scorefam=np.mean([test(y[24:],u) for y in z[4:]])
    print('family',fam,'offset variation norm',nuis,'interaction size',np.linalg.norm(interaction,axis=-1).mean(),'family extrapolation',scorefam)
    print('all sign worst',np.min([ndtr((y[24:]-mu)@w*Y/(.002*np.linalg.norm(w))).mean(0)for y in z for mu,w in [fit(y[:24])]]))
    # Replace true outputs with exact parity-null subset, remove X·Y Walsh component.
    z=z-((z*Y[None,None,:,None]).mean(2))[:,:,None,:]*Y[None,None,:,None]
    print('null parity subtracted',np.max([score(y).mean()for y in z]))
