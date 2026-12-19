import numpy as np,init
table=np.load('walk.npz')
ids=table['ids']
perm=np.roll(np.arange(125).reshape(25,5),1,axis=1).ravel()
assert np.array_equal(np.sort(perm[ids],axis=1),np.sort(ids[perm],axis=1))
B=table['T']
print('stiffness rms difference',np.sqrt(np.mean((B-B[:,perm])**2)))
for s in ['rest','plus','minus']:
    a=init.prepare(s,'p200',.04,2,720)
    f=next(a[-1])
    print(s,a[:2],f.shape,np.linalg.norm(f))
    if s=='rest':base=f
    else:
        z=np.arange(-a[1]//2+1,a[1]//2+1)*.04+100
        assert np.max(abs(f[...,abs(z)<100]-base[...,abs(z)<100]))==0
