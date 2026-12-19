from combine import *
for k in ('reverse','mirror'):
 files=[Path('data')/('w_'+name(('b',220,j,k,2,.05,1100))) for j in (0,1,2,-2,-1)]
 if not all(p.exists() for p in files):continue
 Z=[np.load(p) for p in files]
 external=np.load(f'../tide/external_{k}.npz')['z']
 pred=external[:,:,2]
 val=np.array([f['boost_64_2'] for f in Z])
 j2=np.fft.fft(val,axis=0)[2]/5
 print(k,'direct predicted W2 vs raw shift harmonic 2')
 for i in range(3):
    m=j2[:,i];p=pred[:,i];dot=np.vdot(m,p)/np.linalg.norm(m)/np.linalg.norm(p)
    print(i,norm(m),norm(p),norm(m-p)/norm(m),dot)
