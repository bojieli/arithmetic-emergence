from estimate import *
def filtered(c,s,d,band,iters):
    def vec(x):
        h=filter_t(x,band)
        return np.r_[h.real.ravel(),h.imag.ravel()]
    X=np.linalg.pinv(np.stack([vec(c.A),vec(c.B)],axis=-1))
    Y=np.linalg.pinv(np.stack([vec(c.U),vec(c.V)],axis=-1))
    v=complex(*(Y@vec(d)))
    u=complex(*(X@vec(s-c.z)))
    for _ in range(iters):
        u=complex(*(X@vec(s-c.z-abs(u)**2*c.C-abs(v)**2*c.E)))
    return solve_rates(u,v)
for k in ('variance','intensity','raw'):
    c=Scalar(*inputs('../compact/cal.npz',k,6))
    limits=(-.78,-.56) if k=='raw' else (-.50,-.25)
    for i,(s,d) in enumerate(inputs('../compact/blind.npz',k,5)):
        for it in [0,4]:
            print(k,i,'direct'+str(it),*filtered(c,s,d,limits,it))
