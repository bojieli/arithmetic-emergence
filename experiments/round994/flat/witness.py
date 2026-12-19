from train994 import *
from runpy import run_path
def synth(q):
    k=kernels(q);x,y=design(k)
    a=np.column_stack([np.ones(len(x)),x/x.std(0)])
    coef=np.linalg.lstsq(a,y,rcond=1.e-12)[0]
    v=y-a@coef
    v*=2/np.sum(abs(v))
    centers=np.arange(205,1762)
    t=np.arange(2429)
    p=np.polynomial.Polynomial([1,0,-1])**4
    W=np.arange(-800,801)/800
    scale=16/p(W).sum()
    # Normalize peak on the full kernel grid
    V=np.zeros(len(v)*16);V[::16]=v
    g=np.convolve(V,p(W)*scale)
    peak=np.max(abs(g))
    v/=peak
    # integrate exact compact polynomial at integer grid
    d=np.clip((t[None,:]-centers[:,None])/50,-1,1)
    h=np.zeros_like(t,dtype=float);b=h.copy()
    for offset in range(0,len(v),128):
        i=slice(offset,offset+128)
        h+=v[i]@(50*scale*(p.integ()(d[i])-p.integ()(-1)))
        b+=v[i]@(scale*p(d[i]))
    assert max(abs(h[t>=1811]))<1e-6
    h[t>=1811]=0;h[t<=155]=0
    print(q,'peak, predicted raw shift, coefficient residual',max(abs(b)),v@(1-y)*3165.5,v@x*3165.5)
    np.savez(f'drive_{q}.npz',h=h,b=b,v=v)
if __name__=='__main__':
    for q in 'lmp':synth(q)
