import numpy as np
for w in [5760,11520]:
    names=['W','M','P','414']
    d=[np.load(f'future_{q}_{w}.npz')for q in names]
    x=np.stack([f['odd']for f in d]);y=np.stack([f['even']for f in d])
    for name,z in [('odd',x[None]),('pooled',np.stack([x+y,-x+y]))]:
        for part,sel in [('active',slice(380,w+381)),('late',slice(w+589,w+670))]:
            for j in [3,4]:
                a=z[:,:j,sel]
                ii,kk=np.triu_indices(j,1)
                print(w,name,part,j,'range',np.mean(np.ptp(a,axis=1)**2,(0,1))**.5,'pairwise',np.mean((a[:,ii]-a[:,kk])**2,(0,1,2))**.5)
