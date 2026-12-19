from invert import *
cal=np.load('cal.npz')
for k in cal.files:
 print(k,'shape',cal[k].shape,'max',np.max(abs(cal[k])))
 for mode,sl,r,l in modes():
    if mode in ['diff2','diff3','diff8','diff16','inner3','outer3'] or 'pair' in mode:
        *_,us,ut,ds,dt=inv(cal[k],cal[k][...,0],sl,r,l)
        print(k,mode,'sv',us,ut,ds,dt,'condition',us/ut,ds/dt)
print('common dipole symmetry',np.max(abs(cal['variance'][:,:,0,[0,1,2,4]])))
