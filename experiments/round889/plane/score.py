from run import *
def gap(A):
    w=np.sqrt(np.linalg.eigvalsh(A))
    return ((w[...,1]-w[...,0])/np.sqrt((w**2).mean(axis=-1)))
def mat(y):return y[:,[0,1,1,2]].reshape(N,2,2)
def branches(A):
    angles=np.pi*np.arange(16)/16
    z=np.array([[np.cos(t),np.sin(t)] for t in angles])
    K=A.mean(0)
    measurements=np.array([fast(e@A@e)for e in z])
    return [measurements[:,9].max(),measurements[:,3].mean(),gap(K),np.median(gap(A))]
def score(y,n):
    A=mat(y)
    center=A.mean(0)
    gamma=4*T.min()*(n/2.5*np.sin(np.pi/n))**2
    a=np.trace(center)/2
    # bound finite coupling perturbation, valid for all angles, each mass
    Q=np.linalg.eigvalsh(mat(y[:,3:6]))[:,-1].max()*(2.5/n)**2
    m=mass.max()
    r=m*Q/(1-m/gamma)
    s=np.sqrt(a)
    return np.array([s,a,*y[:,11:14].mean(0),*branches(A),Q,r,y[:,6:9].max(),y[:,9:11].max()])
if __name__=='__main__':
 np.set_printoptions(precision=8,linewidth=205)
 print('n loop, speed K line parallel transverse maxBranch W meanGap medianLabelGap scaledCorrector maxKerror flux rmsDiv')
 for fn in sorted(Path('.').glob('data*.npy')):
    n,l=map(int,fn.stem[4:].split('_'))
    z=np.load(fn)
    a=np.array([score(y,n)for y in z])
    np.savetxt(f'scores{n}_{l}.txt',a)
    print(n,l,'mean',a.mean(0))
    print(n,l,'se',a.std(0,ddof=1)/np.sqrt(len(a)))
    print(n,l,'max',a.max(0))
 print('slopes for side>=32')
 for l in [0,1]:
    v=np.stack([np.loadtxt(f'scores{n}_{l}.txt').mean(0)for n in [32,64,128]])
    x=np.array([1/n for n in [32,64,128]])
    print(l,'negative slope',np.log(v[0]/v[-1])/np.log(4))
    for j in [1,2]:
        print(l,j,'extrap',np.polyfit(x**j,v,1)[1][:5])
