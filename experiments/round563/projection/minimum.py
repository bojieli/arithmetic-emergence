from score import *
rng=np.random.default_rng(563)
def errors(pred):
    a,b,_,p=pred
    return np.maximum(abs(a-L),abs(b-R)),abs(p-y)
for key in ('variance','intensity','raw'):
    c=Scalar(*inputs('../compact/cal.npz',key,6))
    data=np.stack(inputs('../compact/blind.npz',key,5),axis=-1)
    def fit(idx,drift=True):
        def convert(z):
            z=z[idx]
            return (np.diff(z,axis=0) if drift else z).reshape(-1,*z.shape[2:])
        def proj(z1,z2):return np.linalg.pinv(np.stack([convert(z1),convert(z2)],axis=-1))
        s,d=data
        P=proj(c.A,c.B);Q=proj(c.U,c.V)
        u=(P@convert(s-c.z[...,None]));u=u[0]+1j*u[1]
        v=(Q@convert(d));v=v[0]+1j*v[1]
        for _ in range(4):
            x=P@convert(s-c.z[...,None]-abs(u)**2*c.C[...,None]-abs(v)**2*c.E[...,None])
            u=x[0]+1j*x[1]
        cond=max(np.linalg.norm(P),np.linalg.norm(Q))
        return (*errors(solve_rates(u,v)),cond)
    for skip in [1,2,3,4,5,6,8,10,15,20]:
        out=[fit([j,j+skip]) for j in range(681-skip)]
        xa,xy,cond=map(np.array,zip(*out))
        pick=np.argmin(cond)
        print(key,skip,'bestcond',pick,pick+skip,cond[pick],xa[pick].max(),xy[pick].max(),'fraction all pairs passing',np.mean((xa.max(1)<.02)&(xy.max(1)<.025)))
    for n in [3,4,6,8,12,16,32]:
        out=[fit(slice(j,j+n)) for j in range(682-n)]
        xa,xy,cond=map(np.array,zip(*out))
        print(key,n,'consecutive worst',xa.max(),xy.max(),'fraction all pairs passing',np.mean((xa.max(1)<.02)&(xy.max(1)<.025)))
