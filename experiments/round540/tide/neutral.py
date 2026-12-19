from cubic_full import *
buf=np.zeros((1101,60,5,2,5,5),dtype='f')
p,s,sh=solve(buf)
np.savez_compressed('neutral.npz',s=s,sh=sh,z=p)
