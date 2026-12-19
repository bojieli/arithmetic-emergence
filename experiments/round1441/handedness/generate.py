import numpy as np
a,b,c,d=np.loadtxt('../../round1357/long/carriers.txt').reshape(8,4,125)[3]
rows=[]
for t in np.arange(4)*np.pi/10:
 for sign in [1,-1]:
  rows.extend([a*np.cos(t)+b*np.sin(t),sign*(b*np.cos(t)-a*np.sin(t)),c,d])
x=np.array(rows).reshape(4,2,4,125)
assert np.array_equal(x[:,0],x[:,1]*np.array([1,-1,1,1])[None,:,None])
assert np.max(abs(x[0,0]-[a,b,c,d]))==0
np.savetxt('carriers.txt',rows,fmt='%.17g')
