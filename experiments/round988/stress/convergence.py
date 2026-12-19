from summary import *
q=calc(.5,.01)
print('quarter step max',np.max(abs(q),axis=(0,1)))
print('max change, successive extrapolations',np.max(abs((4*q-b)/3-x),axis=(0,1)))
for tag,z in zip('WMP',(4*q-b)/3):
 print(tag,'I+L−E, Bother, Bmean−L, stress closure, moment closure')
 print(z[:,[2,7,8,0,1]].round(4))
print('ratio coarse to intermediate, intermediate to quarter')
for a,b in [(a,b),(b,q)]:
 print(np.min(a[:,:,:2]/b[:,:,:2],axis=(0,1)),np.max(a[:,:,:2]/b[:,:,:2],axis=(0,1)))
