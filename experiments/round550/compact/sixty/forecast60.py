import os,sys
os.chdir('..');sys.path.insert(0,'.')
from general import *
a=np.exp(1j*np.pi/3)
pred=dict(both=predict(a,a),mixed=predict(a,1),full=predict(1,1),C=calibration()[-1])
np.savez('sixty/frozen.npz',**pred)
for k,p in pred.items():print(k,p.mean(0),p[:,1])
