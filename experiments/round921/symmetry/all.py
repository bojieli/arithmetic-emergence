from patch import *
f=ct.CDLL('./all.dylib').mean
f.argtypes=[buf,buf]
w=np.zeros((125,2))
for g in range(125):
    f(np.tile(T[q,g],2),w[g])
np.savetxt('alllabels.txt',w)
print('max Voigt min Reuss',w[:,0].max(),w[:,1].min())
print('relative spread ceiling',np.sqrt(w[:,0].max()/w[:,1].min())-1)
print('Voigt range, Reuss range',np.ptp(w,axis=0))
print('speed interval',np.sqrt(w[:,1].min()),np.sqrt(w[:,0].max()))
