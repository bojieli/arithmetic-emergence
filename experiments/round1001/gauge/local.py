"""Body-only corrector centering for a prefabricated isolated profile.

U is the already scalar-stripped array of shape (2,25,5,20001).
chi is the dimensionless full-box corrector (nz,125).
Return an array for correcting the body *before* adding the incident wave.
Use the original chi for the detached incident field.
"""
import numpy as np
def shift_cell(U,z,center,chi,h,dr,c,alpha=2.,batch=5):
    # Work only where the central derivative can intersect the initial profile.
    i=np.flatnonzero(abs(z-center)<=96+2*h)
    assert i[0]>0 and i[-1]<len(z)-1
    assert np.allclose(np.diff(i),1)
    z0=z[i]-center
    r=np.hypot(np.arange(int(np.ceil(96/dr))+1)[:,None]*dr,z0[None,:])
    q=np.minimum(r/(c*.02),U.shape[-1]-2.)
    lo=q.astype(int); frac=q-lo
    t=np.clip((96-r)/16,0,1)
    taper=t**3*(10+t*(-15+6*t))
    weights=np.arange(len(r),dtype=float);weights[0]=.125
    u=U.reshape(2,125,-1)
    out=np.empty(125)
    for k in range(0,125,batch):
        w=0
        for m,a in enumerate((1.,alpha)):
            x=u[m,k:k+batch]
            v=((1-frac)*x[:,lo]+frac*x[:,lo+1])*taper
            g=v[:,:,2:]-v[:,:,:-2]
            w=w+a*np.einsum('r,krz,krz->kz',weights,g,g,optimize=False)
        integral=w.sum(1)
        out[k:k+batch]=np.divide((w*chi[i[1:-1],k:k+batch].T).sum(1),integral,
                                   out=np.zeros_like(integral),where=integral>0)
    return out
def correct_blocks(body,incident,delta,shift):
    """Inputs are (...,5,nr,nz), delta=(5,1,nz−2) = chi.T[:,None,1:-1]/2, shift=(5,)."""
    body[...,1:-1]+=(delta-.5*shift[:,None,None])*(body[...,2:]-body[...,:-2])
    incident[...,1:-1]+=delta*(incident[...,2:]-incident[...,:-2])
    return body+incident
