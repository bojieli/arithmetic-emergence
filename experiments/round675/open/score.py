import numpy as np
late=[]
for name in ['main','temporal','wide','bare']:
 d=np.loadtxt(name+'.txt')
 assert d.shape[1]==9 and np.isfinite(d).all() and np.array_equal(d[:,0],50*np.arange(len(d)))
 print(name,'last',d[-1,0],'E50@1500',d[30,1],'E50 E100 total |quad| latest',abs(d[-1,[1,2,3,6]]))
 if d[-1,0]<40000:continue
 z=np.abs(d[d[:,0]>30000]).mean(axis=0)
 print('late',z[1:4],'outside',z[3]-z[2],'|quad|',z[6],'pass',d[30,1]>10 and z[2]>10 and z[6]<abs(d[0,6]))
 late.append(z[2])
if len(late)==4:
 print('relative E100 changes',np.array(late)/late[0]-1)
r=np.loadtxt('../../round654/formation/gaussian_1e-05_.05.txt')
print('radial mean every 500',r[61:81,5:8].mean(axis=0)*4*np.pi)
