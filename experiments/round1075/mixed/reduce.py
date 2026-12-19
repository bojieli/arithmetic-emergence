import sys,numpy as np
def read(src,h,T,job):
    count,frames,width=np.frombuffer(src.read(12),dtype='i')
    assert frames==T
    z=(np.arange(width)-width//2)*h
    twiddle=np.exp(4j*np.pi*np.arange(5)/5)/5
    saved=np.zeros((frames+1,5,125))
    loc=np.load("paths.npz")[sys.argv[4].split("_")[0]] if T>2 else np.zeros((3,T+1))
    old={};phase={}
    for t in range(frames+1):
        for g in range(count):
            raw=np.frombuffer(src.read(8*125*width),dtype='d').reshape(25,5,width)
            empty=g==1 or (job[:-3],g) in [('l',1),('p',1),('m',1),('w',0)]
            m=raw.mean(axis=(0,1));j0=width//2
            # Sum label mean and axial slope with symmetric sampling at ±2, ±4
            shift=int(round(2/h))
            slope=(8*(m[j0+shift]-m[j0-shift])-(m[j0+2*shift]-m[j0-2*shift]))/(24.)
            if empty:
                for R in (28,36,42):
                    print(t,g,R,0,0,0,0,m[j0],raw[:,:,j0].std(),slope)
                continue
            if g==0:
                saved[t,0]=raw[:,:,j0].ravel()
            a=np.einsum('ijk,j->ik',raw,twiddle)
            power=np.sum(abs(a)**2,axis=0)
            vol=np.frombuffer(src.read(8*25*241),dtype="d").reshape(25,241)
            assert np.allclose(vol[0],power[::10],atol=1e-15,rtol=1e-8)
            for R in (28.,36.,42.):
                key=(g,R)
                center=0.
                for _ in range(6):
                    weights=np.clip((R-np.abs(z-center))/h+.5,0.,1.)*power
                    center=(weights*z).sum()/weights.sum()
                rms=np.sqrt((weights*(z-center)**2).sum()/weights.sum())
                j=int(np.floor(center/h))+width//2
                sel=np.arange(j-2,j+4)
                sig=np.zeros(25,dtype=complex)
                for k in sel:
                    q=z[sel[sel!=k]]
                    sig+=a[:,k]*np.prod((center-q)/(z[k]-q))
                if g==0 and R==36:
                    for k in sel:
                        q=z[sel[sel!=k]]
                        saved[t,1]+=raw[:,:,k].ravel()*np.prod((center-q)/(z[k]-q))
                    if T>2:assert abs(center-loc[2,t])<1e-6
                    for ii,xx in enumerate([loc[0,t],loc[1,t],loc[0,t]+.04],2):
                        a0=width//2+int(np.floor(xx/h))
                        ix=np.arange(a0-2,a0+4)
                        for k in ix:
                            ax=z[ix[ix!=k]]
                            saved[t,ii]+=raw[:,:,k].ravel()*np.prod((xx-ax)/(z[k]-ax))
                if not t:phase[key]=0.
                else:phase[key]+=np.angle(np.vdot(old[key],sig))
                old[key]=sig
                assert np.isfinite(phase[key]+center+rms) and abs(center)<5.5
                print(t,g,int(R),center,rms,np.linalg.norm(sig),phase[key],raw[:,:,width//2].mean(),raw[:,:,j0].std(),slope)
    assert not src.read(1)
    np.save(sys.argv[4]+'.npy',saved)
if __name__=='__main__':read(sys.stdin.buffer,float(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
