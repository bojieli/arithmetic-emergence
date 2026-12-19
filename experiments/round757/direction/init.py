from pathlib import Path
import numpy as np,sys
c=.712768189823743
def profile():
    f=Path('weak.npz')
    a=np.load(f if f.exists() else '../../round494/moving/weak.npz')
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
def data(law):
    f=Path('0_2.bin' if law=='tour' else '2_2.bin')
    with open(f if f.exists() else '../../round741/boost/'+str(f),'rb') as src:
        L=np.fromfile(src,'i',1)[0]
        ids=np.fromfile(src,'i',625).reshape(125,5)
        np.fromfile(src,'d',250)
        d=np.fromfile(src,'d').reshape(L,125)
    assert np.allclose((1/d).mean(0),c**-2)
    chi=np.roll(np.cumsum(c*c/d-1,axis=0),1,axis=0)
    chi-=chi.mean(0)
    assert np.max(abs(np.roll(chi,-1,axis=0)-chi-(c*c/d-1)))<1e-11
    return ids,d,chi
def prepare(law,job,h,dr,T):
    ids,d,chi=data(law)
    Q,U=profile()
    D=240 if job.endswith('240') else 200
    s=1
    pair=job.startswith('pair') or job.startswith('raw')
    centers=(-D/2,D/2) if pair else (0.,)
    # identical boxes within each medium, ensure phase-matched isolated sensor
    nr=int(np.ceil((c*T+58)/dr))+4
    half=int(np.ceil(((1.45 if law=='tour' else c)*T+178)/h))+4
    z=np.arange(-half,half+1)*h
    ids_z=np.arange(-half,half+1)%len(d)
    assert abs(D/2/h/len(d)-round(D/2/h/len(d)))<1e-9
    def blocks():
        for m in range(25):
            for i0 in range(0,nr,12):
                rho=np.arange(i0,min(i0+12,nr))[:,None]*dr
                fields=np.zeros((2,5,len(rho),len(z)))
                if not pair:fields[0]+=s-1
                for center in centers:
                    r=np.hypot(rho,z-center)
                    # All deviations compact. Select the neutral shell velocity only.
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
                            if k==1:
                                dw=-30*t*t*(1-t)**2/16
                                fields[k,j,I,J]+=float(sys.argv[6])*c*c*Q*dw/np.maximum(rr,1.)
                if law=='tour':
                    for k in (0,1):
                        fields[k]+=chi[ids_z,5*m:5*m+5].T[:,None,:]*np.gradient(fields[k],axis=-1)
                yield fields
    return nr,len(z),ids,d,blocks()
if __name__=='__main__':
    law,job,h,dr,T=sys.argv[1:6]
    nr,nz,idx,d,blocks=prepare(law,job,float(h),float(dr),int(T))
    dest=sys.stdout.buffer
    for a in (np.array([nr,nz,len(d),0],dtype='i'),idx,d.T):
        dest.write(a.tobytes())
    for b in blocks:dest.write(b.tobytes())
