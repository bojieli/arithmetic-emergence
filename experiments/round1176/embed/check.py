import numpy as np
a=np.loadtxt('radial.log',skiprows=1)
b=np.loadtxt('../../round1160/cycles/data.log')
for div,both,eps,k,peak,_,_ in a[:4]:
    x=b[(b[:,0]==5)&(b[:,1]==0)&(b[:,2]==both)&(b[:,3]==div)&(b[:,4]==.05),5].item()
    print('div both peak reference relative',div,both,peak,x,abs(peak/x-1))
    assert abs(peak/x-1)<2e-9
assert a[:4,5].max()<1e-12
print('pure mixed ratios',a[0,4]/a[1,4],a[2,4]/a[3,4])
print('outside normalized',a[4:7,5]/a[4:7,2])
print('response normalized',a[4:7,6]/a[4:7,2]**2)
