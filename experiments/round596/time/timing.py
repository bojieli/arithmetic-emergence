from alias import *
def diagnostics(c,x,D,L,R,g,t,r=1):
    # Compute local derivatives in undifferenced physical amplitude, gain and temporal offset.
    tt=slice(t,t+361)
    u,v=(R+L)/2,(R-L)/2
    p=np.array([u.real,u.imag,v.real,v.imag])
    D0,D1=c.weights(D-.01),c.weights(D+.01)
    W=np.einsum('i,ijklm->jklm',c.weights(D),c.raw)
    response=W@c.feat(p)
    ref=response[tt,r].ravel()
    def norm(a):return np.linalg.norm(a)/np.sqrt(len(a))
    feat=np.stack([(c.feat(p+h)-c.feat(p-h))/.02 for h in .01*np.eye(4)],axis=-1)
    amp=(W@feat)[tt,r].reshape(-1,4)
    slope=(np.einsum('i,ijklm->jklm',(D1-D0)/.02,c.raw)@c.feat(p))[tt,r].ravel()
    origin=np.gradient(response,axis=0)[tt,r].ravel()
    # derivative wrt fractional clock rate relative to first supplied frame
    drift=(np.gradient(response,axis=0)[tt]*np.arange(361)[:,None,None])[:,r].ravel()
    def perp(Q,q):
        return q-Q@np.linalg.lstsq(Q,q,rcond=None)[0]
    U=perp(amp,slope);G=perp(amp,ref)
    dg=perp(np.column_stack([amp,ref]),slope)
    dgt=perp(np.column_stack([amp,ref,origin]),slope)
    dgtd=perp(np.column_stack([amp,ref,origin,drift]),slope)
    error=x[:,r].ravel()/g-ref
    signed=dg@error/(dg@dg)
    corr=U@G/np.linalg.norm(U)/np.linalg.norm(G)
    return corr,*[norm(q)*1e6 for q in (ref,error,U,dg,dgt,dgtd)],signed
if __name__=='__main__':
    c=Fit()
    for i,(x,t,D,L,R,g) in enumerate(obs()):
        for j,r in enumerate([0,1,slice(None)]):
            print(i,j,*diagnostics(c,x,D,L,R,g,t,r))
