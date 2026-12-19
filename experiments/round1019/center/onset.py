import numpy as np,sys
sys.path.insert(0,'../../round791/uniform')
from init import data
m=data('tour')[0]
for tag in ['weak','mixed','pure']:
    X=np.load('../../round976/stationary/fields_'+tag+'_0.5_0.04_4.npz')['a']
    v=(X[156]-X[154])/2
    v-=v.mean()
    H=X[155]
    MH=(4*H-H[m[:,1:]].sum(1))/8
    print('QV norm, cosine with MF',tag,np.linalg.norm(v),v@MH/np.linalg.norm(v)/np.linalg.norm(MH))
