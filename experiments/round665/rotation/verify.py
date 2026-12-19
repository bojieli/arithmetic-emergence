from init import *
seeds=range(66501,66517)
r=np.arange(801)
def read(f):
    with open(f,'rb') as h:
        assert np.array_equal(np.fromfile(h,'i',625),idx.ravel())
        assert np.array_equal(np.fromfile(h,'d',5),w)
        q=np.fromfile(h,'d').reshape(2,125,801)
        assert np.isfinite(q).all() and not q[:,:,0].any()
        return q
noise=read('../../round654/formation/gaussian_1e-05.bin')-launch('selected',70,14,1)
for seed in seeds:
    c=orientation(seed)
    f=f'random{seed}_1e-05.bin'
    q=read(f)
    X=launch('random',70,14,1,seed)
    d=np.max(abs(q-X-noise))
    assert d<1.e-14
    a=(X[0,:,1]+1j*X[1,:,1]/m)
    assert np.linalg.norm(a/np.linalg.norm(a)-(c@A)/np.sqrt(125))<1.e-12
    print(f,d)
print('selected',calculate(coeff/np.linalg.norm(coeff)))
print('uniform',calculate(np.eye(5)[0]))
print('previous R654 and R658')
for s in [649,658,659,660]:print(s,calculate(orientation(s)))
