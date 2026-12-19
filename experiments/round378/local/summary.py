import numpy as np
x=np.loadtxt('sweep.txt')
for S in [80,160]:
 a=x[(x[:,2]==S)&(x[:,4]==0)&(x[:,5]==1)]
 print(S,'total minimum and maximum',a[a[:,8].argmin()],a[a[:,8].argmax()])
 print('total distribution',np.unique(a[:,8].round(6),return_counts=True))
 print('mutual distribution',np.unique(a[:,7].round(6),return_counts=True))
for f in [1234,1324]:
 a=x[(x[:,0]==f)&(x[:,2]==160)]
 print(f,len(a),'mean',a.mean(0)[6:],'min',a.min(0)[6:],'max',a.max(0)[6:])
z=np.loadtxt('results.txt')
for s in [20,40,80,160]:
 for t in sorted({160,4*s}):
  a=z[(z[:,2]==s)&(z[:,1]==2640)&(z[:,3]==t)][:2]
  print(s,t,a[1,4:7]/a[0,4:7])
a=np.loadtxt('direct.txt')
print('max relative errors dt=.05',abs(a[a[:,3]==.05,-4:]).max(0))
print('box',np.max(abs(z[z[:,1]==5280,4:7]/z[(z[:,1]==2640)&(z[:,3]==160),4:7]-1),axis=0))
for z0 in z[(z[:,1]==2640)&(z[:,3]==160)&(z[:,2]>=80)]:
 v=x[(x[:,0]==z0[0])&(x[:,2]==z0[2])&(x[:,4]==0)&(x[:,5]==1)]
 if len(v):assert np.allclose(v[0,6:9],z0[4:7],rtol=1e-10,atol=1e-13)
print('shared settings verified')
