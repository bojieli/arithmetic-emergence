from mixed import *
d=np.load('m0.394591845_0.5_500.0_4_0.npz')
X=d['X'][::4][:101];P=d['P'][::4][:101]
r=np.arange(101)
r2=r*r*4*np.pi/125
G=4*X**2
for s in [-1,1]:
 G-=np.roll(X**2,s,axis=1)
 for i in range(5):G[:,i]-=np.roll(X[:,i]**2,(s,i*s),axis=(1,2))
for q in [.5*P**2,.5*np.gradient(X,axis=0)**2,G*X**2/64]:
 print((q.sum((1,2,3))*r2).sum())
