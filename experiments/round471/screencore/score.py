import numpy as np,glob
for name in sorted(glob.glob('*_150.txt')):
    a=np.loadtxt(name,skiprows=1)
    if len(a)<601:continue
    t=a[:,0];E=a[0,4]
    def mean(i,j):return a[(t>i)&(t<=j)].mean(axis=0)
    nums=[E,mean(100,200)[1]/E,mean(800,1200)[1]/E,mean(800,1200)[2]/E,(mean(100,200)[2]-mean(800,1200)[2])/850,np.max(abs((a[:,4]+a[:,5])/E-1))]
    if t[-1]>=6000:
        nums+=[mean(2000,3000)[1]/E,mean(5000,6000)[1]/E,mean(5000,6000)[2]/E,(mean(2000,3000)[2]-mean(5000,6000)[2])/3000]
    print(name,*['%.6g'%x for x in nums])
