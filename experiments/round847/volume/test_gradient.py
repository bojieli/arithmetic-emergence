from gradient import *
def test():
    # A circular k2 component in the projected eigenspace gives a known spatial derivative.
    ref=V[:,np.argmax(np.linalg.norm(project(V.T),axis=1))]
    A=project(ref)[0]
    a=(2*A[:,None]*np.exp(-4j*np.pi*np.arange(5)/5)).ravel()
    a/=np.linalg.norm(a.real)
    assert np.linalg.norm((np.eye(125)-V@V.T)@a)<1e-9
    z=np.arange(-360,361)*.5
    v=.4435
    freq=.407/predict(v)
    k=freq*v/U**2
    bank=np.empty((241,125,721),dtype='f4')
    for i in t:
        bank[i]=(a[:,None]*np.exp(1j*(i*freq-k*z))).real
    p=t*v
    dp=t*.002
    g=gradient(bank,p)
    x,w=np.polynomial.legendre.leggauss(5)
    shift=sum(weight*gradient(bank,p+(s+1)*dp/2)for s,weight in zip(x,w))*dp/2
    y0,_=phase(sample(bank,p));y1,_=phase(sample(bank,p+dp))
    expected=-.002*k
    obs=slope(y1-y0,40,200)
    fitted=slope(shift,40,200)
    print('gradient true/mean/sample SD',-k,g.mean(),g.std())
    print('expected phase-rate shift, direct resampling, spatial quadrature',expected,obs,fitted)
    assert abs(obs-expected)<1e-8 and abs(fitted-expected)<1e-7
    print('passed')
if __name__=='__main__':test()
