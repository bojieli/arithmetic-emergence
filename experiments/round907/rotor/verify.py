from deep import *
for n in [32,64,128,256]:
    y=np.load(f'aligned{n}.npy')
    p=aligned(n)
    err=[]
    for g in range(N):
        a,r,_=reduced(T[p,g],True)
        err.append(max(y[g,0]-a,a-y[g,0]-r,0))
    print(n,'max direct violation',max(err),'max absolute mixed term and principal stiffness difference',abs(y[:,1]).max(),np.ptp(y[:,[0,2]],axis=1).max(),flush=True)
    assert max(err)<1e-9
