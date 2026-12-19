from probe import *
from retrieve import recover
# Nonlinear instrument records at 24 effective bits for the six-pulse design
for nw in [1,5]:
    N=125*nw
    M,C=make(nw)
    rng=np.random.default_rng(628+N)
    phase=rng.permutation(N)
    G=rng.uniform(.75,1.25,N)
    levels0=levels(nw)
    K=kernels(M)[1]
    truth=K[1:3].T/ranks(nw)
    S=np.load(f'pulses{N}.npz')['S']
    a=np.array([1,-20,64])/45
    # File stores unquantized odd differences, for retrieval interface replay.
    z=(S[:,:,2:5]@a).T[phase]*G[:,None]
    # Unknown channel offsets removed by odd differencing, add arbitrary static readout bias afterward
    z+=rng.uniform(-.1,.1,N)[:,None]
    np.savetxt(f'demo{N}.csv',z,delimiter=',',fmt='%.14g')
    result=recover(np.loadtxt(f'demo{N}.csv',delimiter=','))
    print('demo',N,'nonlinear extrapolated',abs(result-truth[phase]).max(axis=0))
    # Exercise the actual quantizer on the stored signed raw records.
    raw=np.load(f'pulses{N}.npz')['raw']
    unit=.00625/(2**24)
    y=raw[:,phase]*G[None,:,None]
    assert np.max(abs(y))<.00625
    y=2*unit*np.round(y/(2*unit))
    U,V=np.split(y,2,axis=2)
    obs=((U-V)/(2*np.array([.0025,.00125,.000625]))@a).T
    result=recover(obs)
    print('demo',N,'quantized at 24 bits',abs(result-truth[phase]).max(axis=0))
    np.savetxt(f'quantized{N}.csv',obs,delimiter=',',fmt='%.14g')
