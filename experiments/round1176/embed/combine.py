from observer import *
def paired(h):
    y=response(h,True)
    z=.5*(y[:,:,:7]+y[:,:,7:])
    for n in range(1,8):
        w=4.**-np.arange(n)
        v=np.array([np.prod(np.delete(w,j)/np.delete(w-w[j],j))for j in range(n)])
        print('dt nodes norm error',h,n,np.sum(abs(v)),error(estimate(z[:,:,:n]@v)))
for h in [.02,.01]:paired(h)
