from pathlib import Path
import numpy as np,sys
c=.712768189823743
def profile(tag):
    f=Path(tag+'.npz')
    a=np.load(f if f.exists() else '../../round494/moving/'+tag+'.npz')
    w=float(a['w'])
    A=a['A']
    Q=-400*A[-1,0].mean()
    x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
    lookup=np.searchsorted(i[i<=opp],np.minimum(i,opp))
    X=np.zeros((2,25,5,len(A)))
    for j in range(5):
        phase=np.exp(4j*np.pi*j*np.arange(5)/5)
        for m,l in enumerate(lookup):
            if not j:X[0,m]+=A[:,0,l];continue
            v=2*phase[:,None]*(A[:,2*j-1,l]+1j*A[:,2*j,l])
            X[0,m]+=v.real
            X[1,m]+=j*w*v.imag
    return Q,X
def prepare(law,job,h,dr,T):
    table=np.load("walk.npz");ids=table["ids"]
    D=int(job[-3:])
    case=job[:-3]
    assert case in ('l','m','w','p')
    s=1
    centers=[]
    assert case in ('mw','m','w','wm','mm','ww','p','pw','l')
    for side,tag in enumerate(case if len(case)==2 else (case+'-' if case in ('m','p') else ('w-' if case=='l' else '-w'))):
        if tag=='-' or side:continue
        _,U=profile(dict(m='mixed',p='pure',w='weak')[tag])
        U-=U.mean((1,2),keepdims=True)
        if side==1:U*=dict(half=.5,three=.75,full=1.)[law]
        centers.append(((2*side-1)*D/2,U))
    # identical boxes within each medium, ensure phase-matched isolated sensor
    nr=int(np.ceil((c*T+58)/dr))+4
    half=int(np.ceil((1.45*T+178)/h))+4
    z=np.arange(-half,half+1)*h
    L=len(z)
    seq=table['v'][67500-half:67501+half]
    assert len(seq)==L
    bonds=table['T'][seq]
    d=np.roll(bonds,-half,axis=0)
    chi=np.zeros_like(bonds)
    chi[1:]=np.cumsum(c*c/bonds[:-1]-1,axis=0)
    chi-=chi.mean(0)
    assert np.max(abs(np.diff(chi,axis=0)-(c*c/bonds[:-1]-1)))<1e-9
    print('extent',L,'max corrector',np.max(abs(chi))*h,file=sys.stderr)
    # Keep the matter transform exactly as before. The pulse is independent of radius.
    pulse=np.zeros((2,len(z)))
    if law!='rest':
        cache=Path(f'screened_{h}_{T}.npy')
        if cache.exists():
            screened=np.load(cache)
        else:
            from screen import solve
            screened=solve(table,h,T,67500,True)
            import os
            temp=Path(f'cache_{os.getpid()}.npy')
            np.save(temp,screened)
            temp.replace(cache)
        assert screened.shape==chi.shape
        screened-=screened.mean(axis=1,keepdims=True)
        for direction in [-1,1]:
            for tau,weight in [(240,1),(450,-1.974),(660,.991)]:
                u=np.clip(.5+(direction*(z+D/2)/c-tau)/120,0,1)
                amp=-.5*direction*weight*dict(plus=.008,minus=-.008)[law]
                pulse[0]+=amp*u**3*(10+u*(-15+6*u))
                pulse[1]+=amp*(30/120)*u**2*(1-u)**2
    def blocks():
        for m in range(25):
            for i0 in range(0,nr,12):
                rho=np.arange(i0,min(i0+12,nr))[:,None]*dr
                fields=np.zeros((2,5,len(rho),len(z)))
                for center,U in centers:
                    r=np.hypot(rho,z-center)
                    # Remove the complete neutral component before the corrector.
                    I,J=np.where(r<96.)
                    rr=r[I,J]
                    q=s*rr/(c*.02);lo=q.astype(int);frac=q-lo
                    t=np.clip((96-rr)/16,0,1)
                    window=t**3*(10+t*(-15+6*t))
                    for k in (0,1):
                        for j in range(5):
                            row=U[k,m,j]
                            u=((1-frac)*row[lo]+frac*row[lo+1])*(s if k==0 else s*s)
                            fields[k,j,I,J]+=u*window
                # Each label gets the leading harmonic spatial corrector on displacement and velocity.
                delta=.5*chi[:,5*m:5*m+5].T[:,None,1:-1]
                fields[:,:,:,1:-1]+=delta*(fields[:,:,:,2:]-fields[:,:,:,:-2])
                if law!='rest':
                    fields+=pulse[:,None,None,:]
                    delta=.5*screened[:,5*m:5*m+5].T[:,None,1:-1]
                    fields[:,:,:,1:-1]+=delta*(pulse[:,None,None,2:]-pulse[:,None,None,:-2])
                yield fields
    return nr,len(z),ids,d,blocks()
if __name__=='__main__':
    law,job,h,dr,T=sys.argv[1:]
    nr,nz,idx,d,blocks=prepare(law,job,float(h),float(dr),int(T))
    dest=sys.stdout.buffer
    for a in (np.array([nr,nz,len(d),0],dtype='i'),idx,d.T):
        dest.write(a.tobytes())
    for b in blocks:dest.write(b.tobytes())
