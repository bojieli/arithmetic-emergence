import sys,numpy as np
def read(src,h,T):
    count,frames,width=np.frombuffer(src.read(12),dtype='i')
    assert frames==T
    z=(np.arange(width)-width//2)*h
    twiddle=np.exp(4j*np.pi*np.arange(5)/5)/5
    old={};phase={}
    for t in range(frames+1):
        for g in range(count):
            raw=np.frombuffer(src.read(8*125*width),dtype='d').reshape(25,5,width)
            a=np.einsum('ijk,j->ik',raw,twiddle)
            power=np.sum(abs(a)**2,axis=0)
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
                if not t:phase[key]=0.
                else:phase[key]+=np.angle(np.vdot(old[key],sig))
                old[key]=sig
                assert np.isfinite(phase[key]+center+rms) and abs(center)<5.5
                print(t,g,int(R),center,rms,np.linalg.norm(sig),phase[key],raw[:,:,width//2].mean())
    assert not src.read(1)
if __name__=='__main__':read(sys.stdin.buffer,float(sys.argv[1]),int(sys.argv[2]))
