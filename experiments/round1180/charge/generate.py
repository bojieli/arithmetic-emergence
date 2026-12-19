import numpy as np,sys
sys.path.insert(0,'../../round718/mixing')
from cell import G,M,indices
N=125
idx=np.stack([np.where(m<0)[0]for m in M]).astype('i')
T=indices(G)
rng=np.random.default_rng(1180)
with open('input.bin','wb')as f:
    idx.tofile(f)
    for key in ('X','Z'):
        step=T[25 if key=='X' else 1]
        mat=np.stack([np.arange(N),step,step[step],step[step[step]],step[step[step[step]]]]).T
        assert np.array_equal(step[mat[:,-1]],mat[:,0])
        assert np.max(abs(M[step][:,step]-M))==0
        assert np.max(abs(np.linalg.matrix_power(np.eye(N)[step],5)-np.eye(N)))==0
        mat.astype('i').tofile(f)
        a=np.array(G)
        for k in (1,2):
            if key=='X':y=np.exp(2j*np.pi*k*a[:,0]/5)
            else:
                z=rng.normal(size=25)+1j*rng.normal(size=25)
                y=np.repeat(z,5)*np.exp(2j*np.pi*k*a[:,2]/5)/np.sqrt(np.mean(abs(z)**2))
            assert np.max(abs(y[step]-y*np.exp(2j*np.pi*k/5)))<1e-12
            np.ascontiguousarray(y.real).tofile(f)
            np.ascontiguousarray(y.imag*(np.sin(k*np.pi/5)/np.sqrt(2))).tofile(f)
