import numpy as np
def read(tag):
 a=np.load('compact/'+tag+'-modes.npz')['nominal']
 q=a[:,5]+1j*a[:,6]
 p=-np.r_[0,np.cumsum(np.angle(q[1:]*np.conj(q[:-1])))]
 assert np.all(np.diff(p)>0)
 return p
r=read('rest');m=read('wide')
d1,d2=r[2074]-m[2396],m[3591]-r[3110]
print('lower gap and upper gap radians',d1,d2)
R=3110-2074;M=(3591-2396)*np.sqrt(.75)
assert min(d1,d2)>0 and R>M>=1000
print('R,M, lower bound ppm, contradiction at 500 ppm',R,M,1e6*(R-M)/(R+M),R*.9995-M*1.0005)
