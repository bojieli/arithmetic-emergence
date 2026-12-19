import numpy as np,sys,subprocess
from pathlib import Path
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
def solve(tag,T,w,h,dt):
    L=int((T+50)/h)+5
    idx=data('tour')[0]
    _,U=profile(tag)
    U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
    r=np.arange(L)*h
    d=np.clip((96-r*c)/16,0,1)
    f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
    x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
    cl=(np.searchsorted(i[i<=opp],np.minimum(i,opp))[:,None]*5+np.arange(5)).ravel()
    rep=np.unique(cl,return_index=True)[1]
    assert np.array_equal(f[:,rep][:,cl],f)
    nb=np.sort(cl[idx[:,1:]],1)
    assert np.array_equal(nb[rep][cl],nb)
    f=f[:,rep]
    idx=cl[idx[rep]]
    init=idx.astype('i').tobytes()+f.tobytes()
    def quad(n):
        raw=subprocess.check_output(['./wave',str(L),str(h),str(dt),str(T),str(n)],input=init)
        return np.frombuffer(raw,'d').reshape(T+1,196)[:,130:195][:,cl]
    Y=quad(2)-quad(1)
    raw=subprocess.check_output(['./mono',str(T),str(w),str(h),str(dt),str(L)],input=init)
    a=np.frombuffer(raw,'d')
    R=a[:-130].reshape(T+1,-1,65)[:,:,cl]
    return R,a[-65:][cl],Y,a[-130:-65][cl]
def phaseproj(X,d):
    ph=np.exp(4j*np.pi*np.arange(5)/5)
    a=X.reshape(len(X),25,5)@ph
    v=a[0].copy()
    v/=np.linalg.norm(v)
    y=d.reshape(len(X),-1,25,5)@ph
    return np.imag((y@v.conj())/(a@v.conj())[:,None])
def fit(A,b):
    s=np.linalg.svd(A,compute_uv=False)
    C=np.linalg.lstsq(A,b,rcond=1e-11)[0]
    r=np.linalg.norm(A@C-b)/np.linalg.norm(b)
    return '%d %.4g %.5g %.5g'%(np.sum(s>s[0]*1e-10),s[0]/s[-1],r,np.linalg.norm(C))
def run(tag,w=4,h=1.,dt=.0625,T=219):
    R,diag,Y,ray=solve(tag,T,w,h,dt)
    base=Path('../../round976/stationary')
    def get(j):return np.load(base/f'fields_{tag}_1.0_0.0625_{j}.npz')
    X=R[:,0]
    print(tag,w,h,dt,flush=True)
    if h==1:
        y0=(get(2)['y']-get(1)['y'])[:T+1]
        print('isolated and Y mismatch vs R976',abs(X-get(1)['a'][:T+1]).max(),abs(Y-y0).max())
        assert abs(Y-y0).max()<1.e-8
    m=data('tour')[0]
    H=X[155]
    MH=(4*H-H[m[:,1:]].sum(1))/8
    print('onset norm M, phase diagonal/neutral',np.linalg.norm(MH),-.5*phaseproj(X,np.broadcast_to(diag,X.shape))[155,0],diag.mean()/2)
    v=np.gradient(X,axis=0)[155]
    print('cosine MF vs sampled velocity',(MH@v/np.linalg.norm(MH)/np.linalg.norm(v)))
    v=v-v.mean()
    print('plane ray norm, cosine QV',np.linalg.norm(ray),ray@v/np.linalg.norm(v)/np.linalg.norm(ray))
    t=np.arange(T+1)
    P=R[:,1:].copy()
    J=P.shape[1]
    # Add free center contribution to scattered histories
    for j in range(J):
        P[:,j]+=np.maximum(0,1-np.abs((t-155)/w-j-1))[:,None]
    phase=phaseproj(X,P);py=phaseproj(X,Y)[:,0]
    print('prefront contamination',abs(P[t<155]).max(),abs(Y[t<155]).max())
    for n in [J//2,J]:
        ix=155+w*np.arange(1,n+1)
        A=P[ix,:n]
        y=Y[ix]
        def flat(a):return np.moveaxis(a,1,-1).reshape(-1,n)
        print('prefix',n,'amplitude',np.linalg.norm(y),'full',fit(flat(A),y.ravel()),'neutral',fit(A.mean(2),y.mean(1)),'phase',fit(phase[ix,:n],py[ix]))
        g=np.linalg.solve(phase[ix,:n],py[ix])
        print('phase-fit integral',w*(sum(g)-.5*g[-1]),'full residual',np.linalg.norm(flat(A)@g-y.ravel())/np.linalg.norm(y))
        v=np.gradient(X,axis=0)[ix]
        res=y-v*((y*v).sum(1)/(v*v).sum(1))[:,None]
        print('time warp residual',np.linalg.norm(res)/np.linalg.norm(y),'rms scaled',np.sqrt(np.mean(res**2))*.0031655**2)
        def orth(a):
            return a-v[:,None,:]*((a*v[:,None,:]).sum(2)/(v*v).sum(1)[:,None])[:,:,None]
        joint=fit(flat(orth(A)),res.ravel())
        print('joint',joint,'residual relative to original',float(joint.split()[2])*np.linalg.norm(res)/np.linalg.norm(y))
        # compare scalar coefficients selected on neutral samples
        f=np.linalg.solve(A.mean(2),y.mean(1))
        print('from neutral',np.linalg.norm(flat(A)@f-y.ravel())/np.linalg.norm(y),'actual phase max',abs(py[ix]).max())
if __name__=='__main__':
 for tag in sys.argv[1:] or ['weak','mixed','pure']:
    run(tag)
    run(tag,4,.5,.04)
    if tag=='mixed':run(tag,2,.5,.04)
