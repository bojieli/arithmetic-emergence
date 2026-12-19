import numpy as np
arr={}
for line in open('scores.txt').readlines()[1:]:
 mode,h,d,w,r,tag,*a=line.split()
 arr[mode,float(h),float(d),int(w),int(r),tag]=np.array(a,float)
def table(mode='std',h=.5,d=.04,r=36):
 return np.array([[arr[('std' if w==600 else mode),h,d,w,r,tag] for tag in ['weak','mixed','pure']] for w in ([150,300,450,600] if h<1 else [300,450,600])])
a=table()
for mode in ['std','delay','coast']:
 x=table(mode)
 print(mode,'ranges stress energy raw and mean offset from point')
 print(np.ptp(x,axis=1)[:,[0,1,3,5]])
 print('individual stress and energy')
 print(x[:,:,0]);print(x[:,:,1])
for h,dt in [(1.,.04),(.5,.02)]:
 x=table(h=h,d=dt)
 print(h,dt,'max variation in estimates',np.max(abs(a[-len(x):]-x),axis=(0,1))[:5])
 print('ranges',np.ptp(x,axis=1)[:,:2])
 print('max balance errors',np.max(abs(x),axis=(0,1))[-3:])
for r in [28,36,42]:
 x=table(r=r)
 print('R',r,'max abs err',np.max(abs(x[:,:,:2]-1),axis=(0,1)),'max spread',np.max(np.ptp(x[:,:,:2],axis=1),axis=0))
