from infer import *
import json
A,X=affine(p4(275))
basis=np.concatenate((A[...,None],X),axis=-1)
U=np.stack([np.linalg.qr(basis[t:t+361].reshape(-1,9))[0] for t in range(121)])
for n in [563,566,572,579,590]:
    folder=Path(f'../../round{n}/compact')
    raw=np.load(folder/'blind.npz')['raw']
    Y=np.stack([raw[t:t+361].reshape(-1,5) for t in range(121)],axis=1).reshape(361*4,121*5)
    z=(U.reshape(121*361*4,9).reshape(121,361*4,9).transpose(0,2,1).reshape(-1,361*4)@Y).reshape(121,9,121,5)
    err=np.sqrt(np.sum(Y**2,axis=0).reshape(121,5)-np.sum(z*z,axis=1))
    for i,s in enumerate(json.loads((folder/'sealed.json').read_text())['cases']):
        d=s.get('distance',290 if n==572 else 260)
        index=np.argmin(err[:,:,i],axis=0)
        rank=np.argsort(np.argsort(err[:,:,i],axis=0),axis=0).diagonal()+1
        print(n,i,d,'correct',sum(index==np.arange(121)),'maxrank',max(rank),'minratio',np.min(np.partition(err[:,:,i],1,axis=0)[1]/np.min(err[:,:,i],axis=0)))
