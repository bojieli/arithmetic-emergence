from geo import *
def path(x):
    y=aligned(x)
    j=y.reshape(len(y),5,5)
    k=(-np.arange(5))%5
    even=.5*(y+j[:,k][:,:,k].reshape(y.shape))
    odd=y-even
    f=np.fft.fft2(j,axes=(1,2)).reshape(len(y),25)/5
    w=overlap(y,y).sum(1)
    assert np.min(w.real)>.8
    part=np.column_stack([overlap(even,even).sum(1),overlap(odd,odd).sum(1),overlap(f,f)])
    scale=np.angle(w)/w.imag
    val=np.vstack([np.zeros(part.shape[1]),np.cumsum(part.imag*scale[:,None],axis=0)])
    np.testing.assert_allclose(val[:,:2].sum(1),V.phase(x)-phase(x,'project'),rtol=0,atol=1.e-9)
    return val
def split_abs(q):
    a=load('rest',q)[:,1]
    r=path(a)
    unit=1e6/slope(V.phase(a))
    print(q,'rest geometry even odd',np.round(slope(r)[:2]*unit,4))
    for tag in ['plus','minus']:
        z=load(tag,q)[:,1];p=path(z)
        base=V.phase(a)+phase(z,'project')-phase(a,'project')
        inv=CubicSpline(V.phase(a),T)
        u=inv(base,1)
        np.divide(inv(V.phase(z))-inv(base),np.sum((p-r)[:,:2],1),out=u,where=abs(V.phase(z)-base)>1e-8)
        w=slope((p-r)*u[:,None])*1e6
        print(q,tag,'absolute geometric even odd',np.round(slope(p)[:2]*unit,4),'exact relative',np.round(w[:2],4),'Fourier',w[2:].reshape(5,5).round(3))
        assert abs(w[2:].sum()-w[:2].sum())<1e-6
if __name__=='__main__':
    for q in sys.argv[1]:split_abs(q)
