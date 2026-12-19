import numpy as np
for medium in range(3):
    with open(f'../../round721/tour/0_{medium}.bin','rb') as f:
        l=np.fromfile(f,'i',1)[0]
        idx=np.fromfile(f,'i',625).reshape(125,5)
        _=np.fromfile(f,'d',125);d=np.fromfile(f,'d').reshape(l,125)
    M=np.zeros((125,125));M[np.arange(125)[:,None],idx]=np.array([4,-1,-1,-1,-1])/8
    for k in (1,2):
        x,y,z=np.indices((5,5,5)).reshape(3,-1)
        H=(np.diag(4-2*np.cos(2*np.pi*k*np.arange(5)/5))-np.roll(np.eye(5),1,axis=0)-np.roll(np.eye(5),-1,axis=0))/8
        lam,v=np.linalg.eigh(H)
        u=np.sqrt(5)*v[x,0]*np.sign(v[0,0])*np.exp(2j*np.pi*k*z/5)
        assert abs(M@u-lam[0]*u).max()<1.e-12 and abs(np.mean(u*u))<1.e-12
        print(medium,k,l,np.sqrt(lam[0]),1/np.sqrt(np.mean(1/d)))
        with open(f'{medium}_{k}.bin','wb') as f:
            np.array([l],np.int32).tofile(f);idx.tofile(f);u.real.tofile(f);u.imag.tofile(f);d.tofile(f)
