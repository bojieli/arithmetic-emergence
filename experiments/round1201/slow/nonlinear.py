from gap import *
lam,V=np.linalg.eig(block(2,A))
idx=np.argmax(abs(lam));rho=abs(lam[idx])
u,v=V[:,idx].real
wave=np.cos(2*np.pi*2*np.arange(P)/P)[:,None]*np.eye(5)[0][None,:]
# Initialize in exact Floquet direction, with independent unprepared z,p.
def norm(a):
 return np.sqrt(np.sum(a*a)/P)
def dif(a):
 return np.roll(a,-1,axis=0)-a
def adj(a):
 return np.roll(a,1,axis=0)-a
def size(U,V):return np.hypot(norm(V),norm(dif(U))*np.sqrt(B))
def run(N,eps,tol=2e-10):
 h=1/(P*N)
 amp=eps/rho**N/size(u*wave,v*wave)
 U=u*wave*amp;V0=v*wave*amp
 start=np.stack([U,V0,np.zeros_like(U),np.zeros_like(U)]).ravel()
 # z and p below are deviations from the exact background oscillation.
 def rhs(t,Y):
    U,v,z,p=Y.reshape(4,P,5)
    g=dif(U)
    y=z+.5*(g*g)@D.T
    stress=g*(B+np.cos(R*t)*f+y@D)
    force=-adj(stress)-.5*h*h*(1+h*U)*((2*U+h*U*U)@M)
    return np.stack([v,force,R*p,-R*y]).ravel()
 ans=solve_ivp(rhs,[0,N*T],start,method='DOP853',rtol=tol,atol=tol*1e-4*amp,t_eval=[N*T])
 assert ans.success
 U,vf,z,p=ans.y[:,-1].reshape(4,P,5)
 return h,eps/rho**N,size(U,vf),norm(z),norm(p)
print('rho T',rho,T/P)
print('N h initial final delta_z delta_p')
for N in [2,4,8,16,32,64,128,256,512]:
 ans=run(N,.001)
 print(N,*[f'{q:.9g}' for q in ans],flush=True)
 assert .0008<ans[2]<.0012
print('tight N=128',*run(128,.001,2e-12))
