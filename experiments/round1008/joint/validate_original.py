from design import *
q0=np.load('../../round999/common/drive.npz')
v=q0['v'][cen-205]
np.testing.assert_allclose(pulse(v,np.arange(2429)),[q0['b'],q0['h']],atol=1e-8)
for j,q in enumerate('lmp'):
    a=model(q,False)@v*3165.5
    print('R999 recovered',q,a)
    np.testing.assert_allclose(a,np.r_[q0['pred'][j],np.zeros(5)],atol=1e-5)
    if True:
        data=Path('../../round1002/restore')
        z=model(q,True)@v*3165.5
        y=np.einsum('ijk,jk->i',np.load(data/f'obs_{q}.npy'),np.load(data/f'variation_{q}.npy')[:2177])*3165.5
        print('R1002 residuals',q,z-y)
        np.testing.assert_allclose(z,y,atol=.001,rtol=0)
