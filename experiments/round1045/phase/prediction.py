from phase import *
X,d=records(998,'m')
U=X[:,:,1]
t=np.arange(961)
def synth(u,h):
    p=components(u)[0][:,1]
    T=np.round(np.arange(round(960/h)+1)*h,9)
    # center trajectory resampled in the co-rotating frame
    y=CubicSpline(t,u*np.exp(-1j*p[:,None]),axis=0)(T)*np.exp(1j*CubicSpline(t,p)(T)[:,None])
    return T,components(y)[0]
for h in [.2,.4,.6,.8,1.,2.,3.,4.]:
    T,A=synth(U[0],h)
    Z=[synth(z,h)[1] for z in U[1:]]
    out=[age(v,A,T) for v in Z]
    i=np.isclose(T,T.round(),atol=1e-7,rtol=0)
    gap=pair(np.array([stat(v[i],T[i],True) for v in out]))[0,:3]
    ratio=np.sinc(.78918369*h/np.pi)/np.sinc(.78918369/np.pi)
    print(h,*gap,-8598.2233073*ratio)
