import numpy as np
p=np.mean((np.arange(256)/256)**10)
print('marker probability, mean length, search cutoff for p<.01 by independent 11-spaced tests',p,1/p,11*np.ceil(np.log(.005)/np.log(1-p))+5)
z=np.loadtxt('markers.txt',skiprows=1)
for n in np.unique(z[:,0]):
 a=z[z[:,0]==n]
 x=a[:,5]
 y=a[:,8]-a[:,7]
 print(int(n),len(a),'missing fraction',np.mean(a[:,3])/(3*n*n),'speed SE span K84-34 SE',x.mean(),x.std(ddof=1)/np.sqrt(len(x)),a[:,6].mean(),y.mean(),y.std(ddof=1)/np.sqrt(len(x)))
