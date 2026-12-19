from infer import *
def gen(seq,i,sigma,drift):
    rng=np.random.default_rng(5371+i)
    local=np.arange(81)*.05
    off=rng.uniform(-.25,.25,20)
    skew=rng.normal(0,drift,20)
    skew[0]=0.
    times=.5+local[:,None]*(1+skew)+off
    x=interpolate(seq,times)[0]
    y=x+rng.normal(size=x.shape)*sigma
    target=np.stack([(off-off[0]+2*skew)/(1+skew),skew/(1+skew)])
    return CubicSpline(local,y),target
def eq(s,o,skew,n=48,delta=0):
    nodes,ww=np.polynomial.legendre.leggauss(n)
    ticks=(np.array([1.25,2,2.75])[:,None]+nodes*h).ravel()
    weights=np.tile(ww*(1-nodes**2)**4,3)
    d2=np.tile(ww*(-8*(1-nodes**2)**3+48*nodes**2*(1-nodes**2)**2)/h**2,3)
    times=ticks[:,None]-o[0]-(ticks[:,None]-2)*o[1]
    if times.min()<0 or times.max()>4:raise ValueError('range')
    x,v=interpolate(s,times)
    def ev(u):
        R=np.zeros(7500);J=np.zeros((7500,20))
        lib.residual(len(ticks),delta,5,1.,*[a.ctypes.data for a in (D,b,g,x,u,weights,d2,R,J)],n)
        return R,J[:,1:]
    R,J=ev(v)
    if skew:J=np.hstack([J,ev((ticks[:,None,None]-2)*v)[1]])
    return R,J
def solve(s,skew,n=48):
    o=np.zeros((2,20))
    for k in range(10):
        R,J=eq(s,o,skew,n)
        step,_,rank,q=np.linalg.lstsq(J,-R,rcond=1e-10)
        o[:int(skew)+1,1:]+=step.reshape(-1,19)
        if max(abs(step))<1e-9:break
    return o,rank
if __name__=='__main__':
    lib=ct.CDLL('./extend.so')
    lib.residual.restype=None
    lib.residual.argtypes=[ct.c_int]*3+[ct.c_double]+[ct.c_void_p]*9+[ct.c_int]
    for kind in ['mixed','wave']:
        seq=trajectory(kind,.00625)
        for sigma,skew in [(0,True),(1e-5,True),(1e-4,False),(1e-5,False),(0,False)]:
            diff=[]
            for i in range(8):
                s,truth=gen(seq,i,sigma,.001 if skew else 0)
                est,rank=solve(s,skew)
                diff.append(abs(est[:,1:]-truth[:,1:]))
                if not i and not sigma and not skew:
                    rev=CubicSpline(s.x,s(s.x)[::-1])
                    print('reversal',kind,np.max(abs(solve(rev,False)[0]+est)))
                    est0=est+0
                    est0[0,1]+=.000001
                    r,j=eq(s,est,False)
                    print('finite difference err',np.linalg.norm((eq(s,est0,False)[0]-r)/1e-6-j[:,0])/np.linalg.norm(j[:,0]))
            print('extended',kind,sigma,skew,rank,'offset,skew',np.percentile(diff,[50,95,100],axis=(0,2)),flush=True)
        del seq
    t=np.arange(81)/20
    s=CubicSpline(t,np.ones((81,20,625)))
    R,J=eq(s,np.zeros((2,20)),False)
    print('constant',rms(R),np.linalg.matrix_rank(J))
    vel=np.random.default_rng(537).normal(size=20)*.05
    s=CubicSpline(t,np.tile((1+t[:,None]*vel)[:,:,None],(1,1,625)))
    # free dynamics with uncoupled linear histories
    def unc(o):
        yy,v=interpolate(s,times[:,None]-o)
        return (dd@yy.reshape(len(dd),-1)).reshape(20,-1)
    times=(np.array([1.25,2.,2.75])[:,None]+nodes*h).ravel()
    print('free residuals',rms(unc(0)),rms(unc(np.random.default_rng(4).uniform(-.4,.4,20))))
