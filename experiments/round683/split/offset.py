import numpy as np
def load(k):
 a=np.loadtxt(k+'.txt',skiprows=1)
 return a[(a[:,0]%10==0)].reshape(-1,3,11)
a,b=load('sponge'),load('exact')
for start,stop in [(0,1500),(1500,5000),(5000,10000),(10000,20000),(20000,30000),(30000,40000)]:
 p=(a[:,0,0]>=start)&(a[:,0,0]<stop)
 x=a[p]-b[p]
 A=x[:,:,5];r=a[0,:,1]
 print(start,stop,'per radius A',np.round(A.mean(0),6),'S',np.round(x[:,:,3].mean(0),6),'Q',np.round(x[:,:,4].mean(0),6))
 est=-A/(4*np.pi*r)
 print('inferred potential',est.mean(0),'actual',x[:,0,9].mean(),'std across shells',np.mean(np.std(est,axis=1)))
