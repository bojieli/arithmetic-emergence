from test import *
def tone(nw,t,w):
    om=np.sqrt(levels(nw))[1:]
    z=t[:,None]*om
    # Relative-frequency two-derivative Taylor term for sin((1+delta)wt)/((1+delta)w).
    dd=(2*np.sin(z)-2*z*np.cos(z)-z*z*np.sin(z))/om
    print('filtered second derivative max',abs(w@dd).max(axis=1))
def pulse(nw):
    N=nw*125;t,W=weights(nw)
    M,_=make(nw)
    e=levels(nw)
    K=kernels(M)[1];R=ranks(nw)
    Z=K[1:3]/R[:,None]
    H=design(e,t)[:,1:]
    data=np.load(f'pulses{N}.npz')['S']
    scales=np.array([.0025,.00125,.000625])
    # A simulated six-pulse experiment, ± each scale, opposite phases and Richardson extrapolation.
    a=np.array([1,-20,64])/45
    print('N',N,'extrapolation instrument multiplier',abs(a)@(1/scales))
    raw=data[:,:,2:5]
    odd=raw@a
    defect=abs(odd-H@K/N).max()
    print('numerical waveform defect',defect)
    for bits in [20,22,24,26,28]:
        # Symmetric ±.00625 displacement range, rounding bound .00625*2^-bits
        # Test a fully coherent instrument disturbance plus 25% unknown gain per channel.
        G=rng.uniform(.75,1.25,N)
        unit=.00625/(2**bits)
        signs=np.sign(W[1]/R[0]-W[0])
        Y=odd*G+unit*(abs(a)@(1/scales))*signs[:,None]
        err=abs(retrieve(Y,W,R)-Z).max(axis=1)
        worst=defect+unit*(abs(a)@(1/scales))/.75
        cap=[error(W,N,j,r,worst) for j,r in enumerate(R,1)]
        print('bits',bits,'effective eps',worst,'measured',err,'conditional upper',*cap)
    # Finite duration with midpoint as t0. The first sample at pulse midpoint is invalid.
    # Substitute an independent pre-pulse quiescent reading. Linear exact for all later times.
    step=1/1024
    for h in [.125,.5]:
        gain=np.sinc(np.sqrt(e)*h/(2*np.pi))
        truth=H@(K*gain[:,None])/N
        mids=np.arange(round(h/step))*step-h/2+step/2
        X=np.mean(np.stack([design(e,t-u)[:,1:] for u in mids]),axis=0)
        obs=X@K/N;obs[0]=0.
        print('duration',h,'midpoint approximation max',abs(obs-truth).max(),'normalized corrected error',abs(retrieve(obs,W,R)/gain[1:3,None]-Z).max())
    W=certified(nw,160,2,True)
    tone(nw,t,W)
    # One stationary detector and sequential local impulses by reciprocity.
    scale=rng.uniform(.6,1.3,N)
    perm=rng.permutation(N)
    o=rng.integers(N)
    u,V=np.linalg.eigh(M)
    response=(design(np.maximum(0,u),t)[:,1:]*V[o])@V.T
    H2=retrieve(response[:,perm]*scale+rng.uniform(-1e-7,1e-7,response.shape)*scale,W,R)
    print('one detector sequential unknown inputs',sortederr(H2,Z))
for nw in [1,5]:pulse(nw)
