import numpy as np
from pathlib import Path
def read(tag,on):
    lines=Path(f'{tag}{on}.txt').read_text().splitlines()
    def rows(c):
        return np.array([list(map(float,s.split()[1:])) for s in lines if s.startswith(c+' ')])
    E,F=rows('E'),rows('F')
    assert E.shape==(2601,8) and F.shape==(336,13)
    assert np.isfinite(E).all() and np.isfinite(F).all()
    assert np.all(E[:,0]==np.arange(0,1300001,500))
    D=E[401:601].mean(0)-E[2401:2601].mean(0)
    print(tag,on,'D100 D150 D400 D1200 Donset',*D[1:6])
    print('radius Hann total carrier second H L R692 exact_energy_loss−total')
    flux={}
    for i,r in enumerate([150,400,1200,on]):
        for t in [0,1]:
            A=F[(F[:,0]>=250000)&(F[:,1]<=1250000)&(F[:,2]==r)&(F[:,3]==t)]
            def a(z,j):
                B=A[A[:,4]==z]
                assert np.array_equal(B[:,0],np.arange(250000,1250000,100000))
                return 1e5*B[:,j].sum()
            row=np.array([a(0,6),a(1,7),a(0,7),a(0,8),a(0,9),a(2,8)])
            print(r,t,*['%.8g'%x for x in row],E[500,2+i]-E[2500,2+i]-row[0])
            if t==0:flux[r]=row
    print('shell delta',E[2500,5]-E[2500,4]-E[500,5]+E[500,4],'flux deltas',flux[1200]-flux[on])
    return D[2],flux[on][3],flux[on][4]
if __name__=='__main__':
    gates=[];state=[]
    for on in (2400,3200):
        d,h,l=read('npair',on)
        ds,hs,ls=read('nsel',on)
        checks=[h>.10,h>3*abs(hs),abs(l)<.10,abs(l)<.5*h,d>.40,ds<.15]
        print(on,'gates 1a,b 2a,b 3c,d',list(map(bool,checks)))
        gates.extend(checks)
        state.append((d,h))
    dd,dh=np.abs(np.diff(state,axis=0))[0]
    print('gate 3a,b',dh<.08,dd<.12,'differences',dh,dd)
    print('joint',all(gates) and dh<.08 and dd<.12)
