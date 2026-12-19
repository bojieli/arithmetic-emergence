"""Post-test. Bound phase excess associated with delayed tracking."""
import numpy as np
for h in (.25,.125):
 for A in (1,.0625):
    for eta in (0,.1,.25,.7):
        b=np.loadtxt(f'{h}_{A}_{eta}.dat')
        terms=[]
        for m in (1,2):
            j=3+6*m
            pos=b[:,j]
            v=np.diff(pos)*4/np.sqrt(.95)
            # raw estimate index l+1 is centered at l.
            raw=b[1:,j+5]/np.sqrt(.95)
            raw=.5*(raw[512:832]+raw[513:833])
            v=v[512:832]
            assert max(abs(raw))<1
            diff=np.arctanh(v)-np.arctanh(raw)
            tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))*.25]
            extra=np.r_[0,np.cumsum(np.sqrt(1-v*v)*(np.cosh(diff)-1))*.25]
            i,l=np.where(tau[None,:]-tau[:,None]>=32)
            terms.append((max(abs(v-raw)),max((extra[l]-extra[i])/(tau[l]-tau[i]))*1e6))
        print(h,A,eta,*terms)
