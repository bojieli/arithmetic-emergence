from validate import *
for i in (2,3):
 w=freq[i]
 for key in ['e150','e100','track']:
    def position(v):return np.load(f'winner_{w}_180_{v}_1_0.05_905_1350.npz')[key]
    pred=10*position(.016)-16*position(.008)
    print(i,key,'prediction',peak(pred[-121:])/width[i],peak(savgol_filter(pred,41,3,deriv=1,delta=.5)[-121:]))
    if Path(f'winner_{w}_180_0.032_1_0.05_905_1350.npz').exists():
        r,_=paths(i,.032,key,1)
        print(i,key,'observed',*(r[k] for k in ('offset','residual','sep','speed','accel','endpoint','mean','maximum')))
