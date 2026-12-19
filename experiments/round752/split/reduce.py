import numpy as np,sys
def read(src,h,T):
    nr,nz,frames,step,taps=np.frombuffer(src.read(20),dtype='i')
    assert frames==T
    z=(np.arange(taps)-taps//2)*h*step
    twiddle=np.exp(4j*np.pi*np.arange(5)/5)/5
    phi=0.
    for t in range(frames+1):
        data=src.read(8*125*taps)
        x=np.frombuffer(data,dtype='d').reshape(25,5,taps)
        a=np.einsum('ijk,j->ik',x,twiddle)
        power=np.sum(abs(a)**2,axis=0)
        center=(power*z).sum()/power.sum()
        width=np.sqrt((power*(z-center)**2).sum()/power.sum())
        def value(center):
            j=np.clip(int(np.floor(center/(h*step)))+taps//2,2,taps-4)
            sel=np.arange(j-2,j+4)
            sig=np.zeros(25,dtype=complex)
            for k in sel:
                q=z[sel[sel!=k]]
                sig+=a[:,k]*np.prod((center-q)/(z[k]-q))
            return sig
        sig=value(center)
        ray=value(.5*.712768189823743*t)
        if t:fixed+=np.angle(np.vdot(last,ray))
        else:fixed=0
        last=ray
        if t:phi+=np.angle(np.vdot(old,sig))
        old=sig
        assert np.isfinite(phi+center+width)
        print(t,center,width,np.linalg.norm(sig),phi,fixed)
    assert not src.read(1)
if __name__=='__main__':read(sys.stdin.buffer,float(sys.argv[1]),int(sys.argv[2]))
