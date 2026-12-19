from score1002 import *
a=np.array([shifts(q,'loaded',.0625)for q in 'lmp'])
b=np.array([shifts(q,'previous',.0625)for q in 'lmp'])
np.set_printoptions(precision=4,suppress=True)
print('W-P primary stripped',b[0]-b[2])
print('W-P primary loaded',a[0]-a[2])
print('per species changes',a-b)
