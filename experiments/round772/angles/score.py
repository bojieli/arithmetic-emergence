import numpy as np
from pathlib import Path
from init import c
Q=.8879636367810232
R=np.array([160,200,240])
mu=np.array([-1,-.8,-.6,0,.6,.8,1])
def read(law,h,dr):
    with open(f'{law}_{h}_{dr}_440.bin','rb') as f:
        nr,nz,T,S,K,n=np.fromfile(f,'i',6)
        assert T==440 and n==21 and K>0 and S%K==0
        t=np.arange(T*S//K+1)*K/S
        d=np.fromfile(f,'d').reshape(len(t),3,7,2)
    assert np.isfinite(d).all() and not d[0].any() and np.all(d[:,:,:,1]>=0)
    return t,-d[:,:,:,0]*R[None,:,None]/(c*Q),d[:,:,:,1]
def onset(t,H,q):
    a=H>q
    hit=a[:-2]&a[1:-1]&a[2:]
    p=hit.argmax(axis=0)
    j,k=np.indices(p.shape)
    v=H[p,j,k];u=H[p-1,j,k]
    valid=hit.any(axis=0)&(p>0)
    delta=(q-u)/np.where(valid,v-u,1)
    return np.where(valid,t[p-1]+(t[1]-t[0])*delta,np.nan),np.where(valid,t[p],np.nan)
def assess(law,h,dr):
    t,H,std=read(law,h,dr)
    late=H[t>=390].mean(0)
    rms=np.sqrt(np.mean((H-H[:,:,3:4])**2,axis=0))
    print(law,h,dr,'peak |H|',abs(H).max(),'late min,max',late.min(),late.max(),'nonuniform max',std.max())
    a,first=onset(t,H,.1);b,_=onset(t,H,.5);d,_=onset(t,H,.9)
    np.savetxt(f'{law}_{h}_{dr}_angles.csv',np.column_stack([y.ravel() for y in [*np.meshgrid(R,mu,indexing='ij'),a,first,b,d,late,rms,std.max(0)]]),fmt='%.10g',delimiter=',',header='R,cos_theta,t10,first,t50,t90,late,rms_vs_transverse,sd_max')
    if law=='linear':
        gates=[abs(late).max()<.1,abs(H).max()<.2]
    else:
        A=np.ptp(a,axis=1);B=abs(np.diff(a,axis=0)-40/c);C=np.ptp(late,axis=1)
        print('10% angles',a,'\nangular spread',A,'max delay err',B.max(),'late range',C,'rms max',rms.max())
        print('first positive axial',first[:,-1],'peak tilt t50',np.max(np.ptp(b,axis=1)),'t90',np.max(np.ptp(d,axis=1)))
        for j in (1,2):
            f=Path('../../round762/emission')/f'{law}_pair{R[j]}_{h}_440_2.txt'
            if f.exists():
                x=np.loadtxt(f)
                aligned=H[::round(1/(t[1]-t[0])),j,-1]
                print('R762 positive-axis max difference',R[j],abs(aligned+x[:,2]*R[j]/(c*Q)).max())
        gates=[A.max()<5,B.max()<4,abs(late-1).max()<.1,C.max()<.03,rms.max()<.03]
    print('gates',list(map(bool,gates)))
    return all(gates)
if __name__=='__main__':
    flags=[]
    for law in ('tour','uniform','linear'):
        for h in ('.08','.04','.02'):
            for dr in ('2','1'):
                try:p=assess(law,h,dr)
                except FileNotFoundError:continue
                if h=='.04' and (law=='tour' or (law=='linear' and dr=='2')):flags.append(p)
    print('primary jobs present',len(flags),'joint',all(flags) if len(flags)==3 else 'incomplete')
