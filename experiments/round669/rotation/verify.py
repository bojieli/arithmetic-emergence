from init import *
from hashlib import sha256
for line in Path('frozen.sha256').read_text().splitlines():
    digest,p=line.split()
    assert sha256(Path(p).read_bytes()).hexdigest()==digest,p
def read(name,header=31):
    with open(name+'_1e-05.bin','rb') as f:
        index=np.fromfile(f,'i',125*header).reshape(125,header)
        wt=np.fromfile(f,'d',header)
        fields=np.fromfile(f,'d').reshape(2,125,801)
    mat=np.zeros((125,125))
    np.add.at(mat,(np.arange(125)[:,None],index),wt)
    return mat,fields
def check():
    for law,T in laws.items():
        assert np.max(abs(T-T.T))<1.e-12
        assert np.max(abs(T@np.ones(125)))<1.e-12
        assert np.max(abs(T@basis[law].T-m*m*basis[law].T))<1.e-12
        assert np.max(abs(basis[law]@basis[law].conj().T/125-np.eye(5)))<1.e-12
        for k in range(5):
            assert np.max(abs(np.linalg.eigvalsh(block(law,k))-np.linalg.eigvalsh(block('n',k))))<1.e-12
            if k==0 or (law=='s' and k in (2,3)):
                assert np.max(abs(block(law,k)-block('n' if not k else 'b',k)))<1.e-12
        print(law,'largest off diagonal',np.max(T-np.diag(T.diagonal())),'norm spectrum error',np.max(abs(np.linalg.eigvalsh(T)-np.linalg.eigvalsh(native))))
    S=np.linalg.svd(A@C.conj().T/125,compute_uv=False)
    print('native/commuting ground-subspace singular values',S)
    assert max(S)<1
    for orientation in ['sel','pair','uni']:
        for law,T in laws.items():
            mat,f=read(law+orientation)
            assert np.max(abs(mat-T))<1.e-12
            shape=prepare(law,orientation)
            U=f[:,:,1:]/r[1:]-noise[:,:,:,][:,:,1:]
            amp=np.vdot(U,shape[:,:,1:])/np.vdot(shape[:,:,1:],shape[:,:,1:])
            assert np.max(np.abs(U-amp*shape[:,:,1:]))<1.e-14
            assert abs(energy(law,shape*amp)-14)<1.e-10
            a=U[0,:,0]+1j*U[1,:,0]/m
            coef=basis[law].conj()@a
            assert np.max(abs(coef/np.linalg.norm(coef)-dirs[orientation]))<1.e-12
        assert np.array_equal(read('s'+orientation)[1],read('equal'+orientation)[1])
        print(orientation,'initial b/s max difference',np.max(abs(read('s'+orientation)[1]-read('b'+orientation)[1])))
    for name,prior in [('nsel','gaussian'),('nuni','uniform')]:
        a=read(name)[1]
        b=read('../../round654/formation/'+prior,5)[1]
        print(name,'native archive max displacement and velocity difference',np.max(abs(a-b),axis=(1,2)))
        assert np.max(abs(a-b))<1.e-12
    print('all checks passed')
if __name__=='__main__':check()
