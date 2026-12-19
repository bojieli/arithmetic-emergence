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
    half=int(np.ceil(((1.45 if law=='tour' else c)*T+178)/h))+4
    z=np.arange(-half,half+1)*h
    ids_z=np.arange(-half,half+1)%len(d)
    assert abs(D/2/h/len(d)-round(D/2/h/len(d)))<1e-9
    b=np.loadtxt("trace.txt")
    B=-b.copy()
    G,dG=-np.loadtxt("grad.txt").T
    slopes=np.gradient(B)
    slopes[-1]=0
    dB=slopes.copy()
    field=np.zeros((2,len(z)))
    for direction in [-1,1]:
        b=B+direction*G
        slopes=dB+direction*dG
        raw=direction*(z+D/2)/c
        x=np.clip(raw,0,720)
        i=np.minimum(x.astype(int),719)
        u=x-i
        y=b[i];v=slopes[i]
        a=3*(b[i+1]-y)-2*v-slopes[i+1]
        cubic=v+slopes[i+1]-2*(b[i+1]-y)
        field[0]+=.5*slopes[-1]*np.maximum(raw-720,0)
        field[0]+=.5*(y+u*(v+u*(a+u*cubic)))
        field[1]+=.5*(v+u*(2*a+3*u*cubic))
    assert np.max(abs(field[:,abs(z+D/2)<96]))==0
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
                fields+=field[:,None,None,:]
                yield fields
    return nr,len(z),ids,d,blocks()
if __name__=='__main__':
    law,job,h,dr,T=sys.argv[1:]
    nr,nz,idx,d,blocks=prepare(law,job,float(h),float(dr),int(T))
    dest=sys.stdout.buffer
    for a in (np.array([nr,nz,len(d),0],dtype='i'),idx,d.T):
        dest.write(a.tobytes())
    for b in blocks:dest.write(b.tobytes())
