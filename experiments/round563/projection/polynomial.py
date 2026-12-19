from score import *
u=np.r_[0,1,-1,0,1j,(1+1j)/2,(L+R)/2]
v=np.r_[0,0,0,1,0,(1-1j)/2,(R-L)/2]
def odd(u,v):return np.stack([v.real,v.imag,(u*v).real,(u*v).imag,(u*v.conjugate()).real,(u*v.conjugate()).imag],axis=-1)
o=odd(u,v)
for k in ['variance','intensity','raw']:
    c=Scalar(*inputs('../compact/cal.npz',k,6))
    data=np.stack(inputs('../compact/cal.npz',k,6)+inputs('../compact/blind.npz',k,5),axis=-1)
    for n in [2,3,4,16]:
        def vec(x):return np.diff(x[:n],axis=0).reshape(-1,*x.shape[2:])
        P=np.linalg.pinv(np.stack([vec(c.A),vec(c.B)],axis=-1))
        e=[]
        for j in range(6,11):
            fit=[i for i in range(11) if i!=j]
            A=np.linalg.lstsq(o[fit],vec(data[1])[...,fit].T,rcond=None)[0]
            s,d=data[...,j]
            def uv(X):return complex(*X[:2]),complex(*X[2:])
            def residual(X):
                a,b=uv(X)
                return np.r_[vec(s-c.z)-vec(c.A)*a.real-vec(c.B)*a.imag-vec(c.C)*abs(a)**2-vec(c.E)*abs(b)**2,vec(d)-odd(a,b)@A]*1e6
            from scipy.optimize import least_squares
            a,b=uv(least_squares(residual,np.zeros(4)).x)
            l,r,_,yr=solve_rates(a,b)
            e.append([abs(a-u[j]),abs(b-v[j]),abs(l-L[j-6]),abs(r-R[j-6]),abs(yr-y[j-6])])
        print(k,n,'max leave one out errors uvLRy',np.max(e,axis=0))
