from check_exact import *
raw=np.loadtxt('profile.txt').T
omega=np.loadtxt('params.txt')[:2]
rows=[]
for n in [8,4,2,1]:
 r,u,a,b=raw[:,::n]
 h=r[1]
 X=np.array([-u,a,b])*r
 rho=1-u
 source=np.array([.5*rho*(m2[0]*a*a+m2[1]*b*b),(m2[0]*rho*rho-omega[0]**2)*a,(m2[1]*rho*rho-omega[1]**2)*b])*r
 z=source[:,1:-1]-B*np.diff(X,n=2,axis=1)/h**2
 err=np.linalg.norm(z,axis=1)/np.linalg.norm(source,axis=1)
 rows.append(dict(h=h,mean=err[0],ordinary=err[1],central=err[2]))
save('residual',rows)
