import numpy as np,sys,os
for f in sys.argv[1:]:
 n=os.stat(f).st_size//(32*5000)
 if not n:continue
 a=np.memmap(f,dtype='complex128',mode='r',shape=(n,5000,2))
 window=np.hanning(5000);window/=window.sum()
 for k,w in enumerate([.581688,-.337017]):
  ds=np.arange(-.002,.00201,.00005)
  basis=np.exp(-2j*np.outer(np.arange(5000),ds+w))*window[:,None]
  q=abs(a[:,:,k]@basis)
  print(f,k)
  np.savetxt(f+'.%d.dat'%k,np.c_[np.arange(n)*10000+5000,w+ds[q.argmax(1)],q.max(1)])
  for i in range(5,n,50):
   v=q[i:i+50];t=np.arange(len(v))*10000
   if len(t)<10:continue
   j=np.argmax(np.median(v,axis=0));b=np.log(v[:,j]);p=np.polyfit(t,b,1)
   print(i*10000,round(w+ds[j],8),'%.4g'%np.exp(b.mean()),'%.4g'%p[0],round(1-np.var(b-p[0]*t)/np.var(b),4))
