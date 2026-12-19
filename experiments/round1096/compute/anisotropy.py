from model import *
for j in [55,67]:
    for key in keys+['ordered']:
        K,_=law(j,key)
        print(j,key,'diagonal range',np.ptp(K.diagonal()),'nonzero neighbors per row',np.sum(abs(K)>1e-9,axis=1).min()-1,np.sum(abs(K)>1e-9,axis=1).max()-1)
