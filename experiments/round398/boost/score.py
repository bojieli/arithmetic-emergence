from pathlib import Path
import numpy as np,sys
def load(f):
 z=np.loadtxt(f)
 assert z.shape==(7,10) and np.isfinite(z).all()
 assert (z[:,0]==[0,2,4,8,16,32,64]).all()
 return z
for h in ['1','.5','.25','.125','.0625']:
 for mu in ['0','1']:
    a,b=[load(f'h{h}_m{mu}_t{t}.dat') for t in ['.0625','.03125']]
    print(h,mu,'peak',b[:,1:4].max(0),'t64',b[-1,1],'step difference',np.max(abs(a[:,1:4]-b[:,1:4]),0),'energy',max(abs(b[:,4])))
    if mu=='0' and float(h)>=.25:
        for t,z in zip(['.0625','.03125'],[a,b]):
            v=np.loadtxt(Path(sys.argv[1])/f'h{h}_{t}.dat')
            diff=abs(z[:len(v),1:4]-v[:,4:7]).max()
            print('CPU',len(v),'diff',diff)
            assert diff<1e-9
