import numpy as np,sys
sys.path.insert(0,'../../round1039/adiabatic')
from family import *
wt=weights[None,None,:]*np.r_[1,2*np.ones(8)][None,:,None]/25
j=np.repeat(np.arange(5),2)[1:][None,:,None]
def terms(r,A,w,rho):
    h=r[1]-r[0]
    x=A.copy();x[:,0]-=rho
    y=x*r[:,None,None]
    V=4*np.pi*h*r[:,None,None]**2
    F,_=kernel(A)
    T=.5*np.sum(V*wt*(w*j*A)**2)
    U=.25*np.sum(V*wt*F*A)
    Q=np.sum(V[:,0]*wt[:,0]*F[:,0])
    Z=np.diff(y,axis=0)/h
    G=2*np.pi*h*(np.sum(wt*Z**2)+2*np.sum(wt*y[:1]**2)/h**2)
    m=np.sum(y[-1,0]*weights)/25
    tail=2*np.pi*m*m/r[-1]
    G-=2*np.pi*(np.sum(wt*y[-1:]**2)-m*m)/r[-1]
    return np.array([T+G+U,2*T+2*G/3,Q,-4*np.pi*m,tail,2*T/w,T,G,U])
def audit(q):
    r,A,w=load(q)
    h=r[1]-r[0];N=4;d=(2*N+1)*n
    X=A.copy();X[:,0]-=1
    rr=np.repeat(r,d)
    y=X.ravel()*rr
    F,allF,D=kernel(A,True)
    G=lap(r,w,h,N,A[-1,0].mean())
    pin=round(5/h)*d+2*n
    Jg=sp.csc_matrix(([1.],([pin],[pin])),shape=G.shape)
    H=sp.bsr_matrix((D,np.arange(len(r)),np.arange(len(r)+1)),shape=G.shape)
    B=(G+Jg+H).tocsc()
    rem=(G@y/rr+F.ravel()).reshape(A.shape)
    V=4*np.pi*h*r[:,None,None]**2
    res=np.sqrt(np.sum(V*wt*rem**2))
    omitted=np.sqrt(sum(np.sum(V[:,0]*wt[:,0]*2*abs(allF[k])**2)for k in range(5,13)))
    z=terms(r,A,w,1)
    print(q,'E I Q tailQ Etail J T G U',*z)
    print(q,'unpinned residual, omitted, pinned maximum',res,omitted,np.max(abs((G+Jg)@y/rr+F.ravel())))
    print(q,'ppm Q/E I/E Q/I Q/Eint Q/Iint',1e6*(z[2]/z[0]-1),1e6*(z[1]/z[0]-1),1e6*(z[2]/z[1]-1),1e6*(z[2]/(z[0]-z[4])-1),1e6*(z[2]/(z[1]-2*z[4]/3)-1))
    step=1e-6
    dlap=lambda s,t:lap(r,w+s,h,N,A[-1,0].mean()+t)
    rhs=(dlap(-step,0)-dlap(step,0))@y/(2*step)
    edge=(dlap(0,-step)-dlap(0,step))@y/(2*step)
    ones=np.zeros_like(A);ones[:,0]=1
    vac=-H@(ones.ravel()*rr)
    v,e,u=(sp.linalg.spsolve(B,np.stack([rhs,edge,vac],1),permc_spec='NATURAL')/rr[:,None]).T.reshape(3,*A.shape)
    def outer(t):return t+e*t[-1,0].mean()/(1-e[-1,0].mean())
    dw=outer(v);du=outer(u+ones)
    def exact(dA,freq,rho):
        a=X*r[:,None,None]
        da=(dA-ones*rho)*r[:,None,None]
        Z=4*np.pi*h*(np.sum(wt*np.diff(a,axis=0)*np.diff(da,axis=0))+2*np.sum(wt*a[:1]*da[:1]))/h**2
        m=np.sum(a[-1,0]*weights)/25
        dm=np.sum(da[-1,0]*weights)/25
        Z-=4*np.pi*(np.sum(wt*a[-1:]*da[-1:])-m*dm)/r[-1]
        dT=np.sum(V*wt*j*j*w*A*(w*dA+freq*A))
        E=dT+Z+np.sum(V*wt*F*dA)
        J=2*dT/w-freq*z[5]/w
        return E,J
    E1,J1=exact(dw,1,0)
    E2,J2=exact(du,0,1)
    Ew,Jw=exact(du-dw*J2/J1,-J2/J1,1)
    print(q,'analytic dE/dJ/ω dEρ_w/E dEρ_J/E dEρ_J/Q dωρ_J/ω Jdrift',E1/J1/w,E2/z[0],Ew/z[0],Ew/z[2],-J2/J1/w,Jw)
    for t in [2.e-6,2.e-7]:
        def deriv(V,fw,fr):
            return (terms(r,A+t*V,w+t*fw,1+t*fr)-terms(r,A-t*V,w-t*fw,1-t*fr))/(2*t)
        Z=deriv(dw,1,0)
        Y=deriv(du,0,1)
        slope=-Y[5]/Z[5]
        R=deriv(du+slope*dw,slope,1)
        print(q,'step,Jw,dEdJ/w, dEdrho_w/E, dEdrho_J/E, dEdrho_J/Q, dωdrho_J/ω, fixed J drift',t,Z[5],Z[0]/Z[5]/w,Y[0]/z[0],R[0]/z[0],R[0]/z[2],slope/w,R[5])
if __name__=='__main__':audit(sys.argv[1])
