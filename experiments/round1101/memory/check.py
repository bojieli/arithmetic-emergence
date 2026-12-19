import numpy as np
from scipy.special import hyp0f1
W=70
r0=10
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
A=.009208151015845567
J0=A*A*np.exp(-r0*r0/W**2)
c=.712768189823743
print('physical width',W*c,'radius',r0*c,'aperture',100*c)
radial=np.arange(0.,840.01,.05)
q=A*np.exp(-.5*(radial/W)**2)
z=np.cos(2*np.pi*np.arange(5)/5)
u=q[:,None]*z
v=m*q[:,None]*np.sin(2*np.pi*np.arange(5)/5)
w=u*(2+u)
E=.5*(v**2+(u*radial[:,None]/W**2)**2)+(w-np.roll(w,1,1))**2/64
print('continuum E0',np.sum(E.mean(1)*4*np.pi*radial**2)*.05)
for idx in [2,3,4,5,6,7,8,9,10]:
 try:t=np.loadtxt(f'{idx}_1.txt')
 except:continue
 if len(t)!=401:continue
 z=t[-101:]
 print(idx,'medJ',np.median(z[:,1])/J0,'E100',np.median(z[:,5])/t[0,4],'max E grow',max(np.diff(t[:,4]))/t[0,4])
 if idx not in [5,10]:continue
 k=np.linspace(0,10.,4001)
 theta=np.sqrt(m*m+(k/W)**2)
 arg=t[:,0:1]*theta[None,:]
 g=k*k*np.exp(-k*k/2);g/=g.sum();g*=np.sinc(k*r0/W/np.pi)
 a=np.cos(arg)@g;b=np.sin(arg)@(m*g/theta);ad=-np.sin(arg)@(theta*g/m)
 ideal=(a*a-b*ad)*A*A/J0
 ratio=t[:,1]/J0
 print('free max absolute error',abs(ratio-ideal).max(),'theory medJ',np.median(ideal[-101:]))
