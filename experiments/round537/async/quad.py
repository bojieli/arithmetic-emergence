import extended as ex
from extended import *
ex.lib=ct.CDLL('./extend.so')
ex.lib.residual.restype=None
ex.lib.residual.argtypes=[ct.c_int]*3+[ct.c_double]+[ct.c_void_p]*9+[ct.c_int]
for kind in ['mixed','wave']:
    seq=trajectory(kind,.00625)
    for sigma in [1e-5,1e-4]:
        err=[]
        for i in range(8):
            s,truth=gen(seq,i,sigma,0)
            est,rank=solve(s,False,96)
            err.extend(abs(est[0,1:]-truth[0,1:]))
        print(kind,sigma,np.percentile(err,[50,95,100]),flush=True)
    del seq
