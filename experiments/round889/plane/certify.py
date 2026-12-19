from score import *
def enclosure(y,n):
    b=T.min()
    h=2.5/n;m=mass.max()
    lam=4*np.sin(np.pi/n)**2
    gamma=lam*b/h**2
    err=2*y[:,9:11].max()**2/(b*lam)
    Q=(h*np.sqrt(np.linalg.eigvalsh(mat(y[:,3:6])).max())+np.sqrt(2)*h*y[:,9:11].max()/(b*lam))**2
    # residual cost greatest on label field where mass of basis is largest
    r=m*Q/(1-m/gamma)+err
    A=mat(y)
    Z=A.mean(0)
    s0=np.linalg.eigvalsh(Z)[0]
    high=0;low=0;ax=0
    for t in np.pi*np.arange(16)/16:
        e=np.array([np.cos(t),np.sin(t)])
        k=e@A@e
        a=k.mean()
        w=np.concatenate([np.linalg.eigvalsh(v.T@(k[:,None]*v))for v in Vblocks])
        high=max(high,np.max(abs(w-a)))
        low=max(low,np.max(abs(w-a))-2*r)
        ax=max(ax,1-np.sqrt(max(0,w.min()+r)/(a-r)),np.sqrt(max(0,w.max()-r)/(a+r))-1)
    cap=high/np.cos(np.pi/16)+2*r
    upper=1-np.sqrt(1-cap/(s0-r))
    return [r,ax,upper]
if __name__=='__main__':
 for fn in sorted(Path('.').glob('data*.npy')):
    n,l=map(int,fn.stem[4:].split('_'))
    y=np.array([enclosure(a,n) for a in np.load(fn)])
    print(n,l,'maxKerror meanLower meanUpper maxUpper certifiedCount',max(y[:,0]),*y[:,1:].mean(0),max(y[:,-1]),sum(y[:,-1]<.01),flush=True)
