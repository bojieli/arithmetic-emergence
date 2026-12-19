import numpy as np,glob
files=glob.glob('*.txt')
assert len(files)==20
for file in sorted(files):
 a=np.loadtxt(file)
 r=a[0,0]
 assert np.isfinite(a).all() and set(a[:,4])=={0,2,4,8,16,r,2*r} and a[:,11].max()<1e-10
 if file.startswith('s_') and a[0,-1]==1:
    np.testing.assert_allclose(a[:,:12],np.loadtxt('run_%d_0_.0625.txt'%r),rtol=1e-6,atol=1e-13)
 if file.startswith('s_'):
    print(file,'max defects',a[:,5:8].max(0),'max high frequency',a[:,12].max())
