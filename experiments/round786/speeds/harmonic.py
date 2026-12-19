from score import *
def run(r,D,lo=560):
    i=load(r,'iso')[:,0,1,:]
    pair=load(r,f'pair{D}')[:,:,1,:]
    t=i[:,0]
    y=pair[:,0,3]-pair[:,1,3]
    phi=pair[:,:,6].mean(1)
    fixed=integral(integral(2*c**3*q/(D-y)**2))
    x=np.linspace(-1,1,761-lo)
    Y=y[lo:]
    result=[]
    for deg,n in [(None,1),(1,1),(2,1),(3,1),(3,2),(3,4),(3,6)]:
        p=phi[lo:] if deg is None else np.polyval(np.polyfit(x,phi[lo:],deg),x)
        cols=[np.ones(len(x)),x,x**2]
        for m in range(1,n+1):
            for j in range(3):
                cols.extend([x**j*np.sin(2*m*p),x**j*np.cos(2*m*p)])
        U=np.array(cols).T
        inverse=np.linalg.pinv(U)
        b=inverse@Y
        result.append([b[2]/(inverse@fixed[lo:])[2],np.mean((Y-U@b)**2)**.5])
    return result
for r in [769,770,771]:
    z=np.array([run(r,D)for D in range(200,321,20)])
    print(r,'means, rms',z.mean(0),'max diff from p2',abs(z[:,:,0]-z[:,0:1,0]).max(0))
