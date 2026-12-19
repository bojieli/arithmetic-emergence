import inspect
from project import *
s=inspect.getsource(project).replace('def project','def quad')
s=s[:s.index(' D=-.5*')]+''' D=-2/(3*np.sqrt(5))*(r*CubicSpline(np.r_[0,r,N*h],np.r_[0,u,0])(r,1)-u)
 T=h*(u@kin(u))
 L=kin(np.eye(N-1))+np.diag(V-mu+6/r**2)
 a=np.minimum(r[:,None],r);b=np.maximum(r[:,None],r)
 P=L-4*h*u[:,None]*u[None,:]*a*a/b**3/5
 vals,evecs=la.eigh(L,driver='evd')
 assert vals[0]>1.e-5
 b=evecs*np.sqrt(vals)
 C=b.T@P@b
 omega,z=la.eigh(C,driver='evd');omega=np.sqrt(omega)
 x=z.T@((evecs.T@D)/np.sqrt(vals))
''' +s[s.index(' energy=h*'):]
exec(s)
for N,h in [(512,.25),(1024,.25),(2048,.25),(1024,.125),(2048,.125),(1536,.0625)]:quad(N,h)
