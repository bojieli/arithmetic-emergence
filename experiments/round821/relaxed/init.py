import numpy as np,sys
from pathlib import Path
c=.712768189823743
def data(law):
    root=Path('.') if Path('0_2.bin').exists() else Path(__file__).resolve().parent
    src=root/('0_2.bin' if law=='tour' else 'tour.bin')
    with src.open('rb') as f:
        L=int(np.fromfile(f,'i',1)[0])
        idx=np.fromfile(f,'i',625).reshape(125,5)
        np.fromfile(f,'d',250)
        coeff=np.fromfile(f,'d').reshape(L,125)
    assert L==(10 if law=="tour" else 125)
    if law.startswith('seed'):
        with open(root/'label.bin','rb') as f:
            tables=np.fromfile(f,'d',125*125).reshape(125,125)
            walks=np.fromfile(f,'u1').reshape(4,80000)
        assert np.allclose(tables[0],coeff[0])
        coeff=tables[np.load(root/'paths.npz')['paths'][int(law[-2]),int(law[-1])]]
    return idx,coeff
def corrector(d):
    k=1/(1/d).mean(axis=0)
    chi=np.cumsum(k/d-1,axis=0)
    chi=np.roll(chi,1,axis=0)
    chi-=chi.mean(axis=0)
    assert np.max(abs(np.roll(chi,-1,axis=0)-chi-k/d+1))<1e-12
    return chi
def generate(law,mode,h,dr,T,correct=False):
    ids,d=data(law)
    # h in physical units. R, Z are detector and finite propagation margins.
    nr=int(np.ceil((c*T+56)/dr))+4
    half=int(np.ceil(((1.45)*T+.5*c*T+56)/h))+4
    z=np.arange(-half,half+1)*h
    a=np.load('profile.npz' if Path('profile.npz').exists() else 'profile.npz')
    w=float(a['w'])
    A,B=a['A'],a['B']
    x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
    lookup=np.searchsorted(i[i<=opp],np.minimum(i,opp))
    beta=float(mode)
    assert 0<=beta<=.5
    gamma=1/np.sqrt(1-beta*beta)
    k=w/c*(gamma*beta if mode!='kick' else .55)
    z0=gamma*z/c
    assert half<40000
    # The domain uses a single contiguous walk segment. Put its midpoint on the axis.
    d=np.roll(d,-40000,axis=0)
    chi=None
    assert not correct
    angles=4*np.pi*np.arange(5)/5
    def blocks():
        for m in range(25):
            l=lookup[m]
            for j0 in range(0,nr,12):
                r0=dr*np.arange(j0,min(nr,j0+12))[:,None]/c
                r=np.hypot(z0,r0)
                g=np.divide(z0,r,out=np.zeros_like(r),where=r>0)
                q=np.minimum(r/.02,20000)
                i=np.minimum(q.astype(int),19999)
                frac=q-i
                def interp(a,j):
                    return a[i,j,l]*(1-frac)+a[i+1,j,l]*frac
                def vals(a,j):
                    if j==0:
                        return np.where(r<=400,interp(a,0),A[-1,0].mean()*(400/np.maximum(r,400))*(1 if a is A else -1/np.maximum(r,400)))
                    return np.where(r<=400,interp(a,j),0)
                X=np.broadcast_to(vals(A,0),(5,)+r.shape).copy()
                P=np.zeros_like(X)
                if beta:P-=gamma*beta*g*vals(B,0)
                for j in range(1,5):
                    ph=2*np.exp(1j*j*(angles[:,None]+k*z))
                    f=vals(A,2*j-1)+1j*vals(A,2*j)
                    v=-1j*j*w*f
                    if beta:v-=beta*g*(vals(B,2*j-1)+1j*vals(B,2*j))
                    for zlabel in range(5):
                        X[zlabel]+=(ph[zlabel]*f).real
                        P[zlabel]+=gamma*(ph[zlabel]*v).real
                X+=float(sys.argv[7])*z[None,None,:]
                if correct:
                    for Y in (X,P):
                        Y+=chi[5*m:5*m+5,None,:]*np.gradient(Y,axis=-1)
                yield np.array([X,P])
    return nr,len(z),ids,d,blocks()
if __name__=='__main__':
    law,mode,h,dr,T=sys.argv[1:6]
    nr,nz,ids,d,blocks=generate(law,mode,float(h),float(dr),int(T),len(sys.argv)>6 and int(sys.argv[6]))
    out=sys.stdout.buffer
    for a in (np.array([nr,nz,len(d),int(law=='linear')],dtype='i'),ids,d.T):
        out.write(a.tobytes())
    for b in blocks:out.write(b.tobytes())
