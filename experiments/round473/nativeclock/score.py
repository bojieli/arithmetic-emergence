from rad import *
def slope(t,y):
 p=np.polyfit(t,y,1)
 return p[0],np.std(y-np.polyval(p,t))
print('w N rev h dt minAmp step center_dW R12_dW R35_dW centerSD R12SD R35SD spread drift')
for w,N,m,h,dt,_ in jobs():
 tag=f'{w}_{N}_{m}_{h}_{dt}'
 data=np.loadtxt(tag+'.txt')
 t=data[:,0]
 z=data[:,1::2]+1j*data[:,2::2]
 angle=np.unwrap(np.angle(z),axis=0)
 amps=abs(z/z[0])
 rates,std=np.array([slope(t,y) for y in angle.T]).T
 drift=np.array([slope(t[:1601],y[:1601])[0]-slope(t[1600:],y[1600:])[0] for y in angle.T])
 print(w,N,m,h,dt,*['%.7g'%v for v in (amps.min(),abs(np.diff(angle,axis=0)).max(),*(rates/w-1),*std,np.ptp(rates)/w,max(abs(drift))/w)])
