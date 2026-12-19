import numpy as np
d=np.loadtxt('pilot.txt')
assert d.shape==(2077,12) and d[-1,0]==40000 and np.isfinite(d).all()
b=np.loadtxt('../../round683/split/local.txt',skiprows=1)
b=b[(b[:,1]==120)&(b[:,0]<=40000)]
t,i,j=np.intersect1d(d[:,0],b[:,0],return_indices=True)
x=np.column_stack([d[i,5:8]*4*np.pi,d[i,11]])
err=np.abs(x-b[j,6:10])
print('matches',len(t),'end',t[-1],'max E50, E100, E150, mu errors',err.max(0))
assert len(t)>100 and t[-1]>=10000 and err.max()<1.e-5
