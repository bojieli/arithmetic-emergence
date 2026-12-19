from solve import *
for m in [1,2]:
 state,T=profile(m,32)
 y0=np.concatenate(state(0))
 def augmented(t,y):
    H=hessian(y[:5])
    V=y[10:].reshape(10,10)
    return np.r_[force(t,y[:10]),np.vstack((V[5:],-H@V[:5])).ravel()]
 y=solve_ivp(augmented,[0,T],np.r_[y0,np.eye(10).ravel()],method='DOP853',rtol=3e-13,atol=1e-14).y[:,-1]
 B=y[10:].reshape(10,10)
 e,v=np.linalg.eig(B)
 j=abs(e).argmax();w=v[:,j].real.copy();w/=np.linalg.norm(w)
 print(m,'lead',e[j], 'residual',np.linalg.norm(B@v[:,j]-e[j]*v[:,j]))
 assert np.linalg.norm(B@v[:,j]-e[j]*v[:,j])<1e-9
 for amp in [1,.5,.125]:
    k=amp*np.array([0,.02,.05,.1])
    for n in [1024,2048,4096]:
        g,mat,s,d=scan(state,T,k,0,amp,n)
        print(m,amp,n,'amplification',np.exp(g*T/amp),'max sym det',s,d)
 for eps in [1e-5,1e-6,1e-7]:
    a,b=[solve_ivp(force,[0,T],y0+sign*eps*w,method='DOP853',rtol=3e-13,atol=1e-14).y[:,-1] for sign in [1,-1]]
    ratio=np.linalg.norm(a-b)/(2*eps)
    if eps==1e-6:assert np.linalg.norm((a-b)/(2*eps)-B@w)<1e-5*np.linalg.norm(B@w)
    print(m,'nonlinear',eps,ratio,'fractional error',abs(ratio/np.linalg.norm(B@w)-1))
    if eps==1e-6:assert abs(ratio/np.linalg.norm(B@w)-1)<1e-5
