from train994 import *
for q in 'lmp':
    orig=np.load('../../round987/adjoint/kernel_'+q+'.npz')
    new=np.load('kernel_'+q+'.npz')
    b,h=[np.vstack([orig[key][0],new[key]]) for key in ['B','H']]
    # Analytical integrated compact-polynomial waveform on adjoint time grid
    p=np.polynomial.Polynomial([1,0,-1])**4
    t=np.arange(-800,801)/800
    scale=16/p(t).sum()
    g=50*scale*p.integ()(t)
    e=fftconvolve(b,(scale*p(t))[None],mode='same',axes=1)
    f=fftconvolve(np.cumsum(h[:,::-1],1)[:,::-1],np.diff(g,prepend=g[0])[None,::-1],mode='same',axes=1)
    a=(e+f[:,:e.shape[1]])[:,205*16:1762*16:16].T
    X=a[:,1:];y=1-a[:,0]
    v=np.load(f'drive_{q}.npz')['v']
    z=np.column_stack([np.ones(len(y)),X/X.std(0)])
    w=y-z@np.linalg.lstsq(z,y,rcond=1.e-12)[0];w*=2/np.sum(abs(w))
    print(q,'exact response previous witness',3165.5*(v@a),'weighted dual lower bound',abs(w@y),'cancellation',max(abs(w@z)))
    print('max waveform response difference from discrete',abs(a-np.column_stack([1-design(kernels(q))[1],design(kernels(q))[0]])).max())
