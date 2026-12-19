import numpy as np
from scipy.linalg import null_space
from scipy.optimize import root
m=5
I=np.eye(m); J=np.ones(m)/m**.5; V=null_space(J[None])
P=I-np.outer(J,J)
B=.95
def case(tag,s,eps):
 T=V; b=lambda z:B+z; db=lambda z:np.ones_like(z);b2=0.
 if tag=='exp':
    b=db=lambda z:B*np.exp(z)
    b2=B
 if tag=='flat':
    b=lambda z:B+z*z
    db=lambda z:2*z
    b2=2.
 if tag=='full':T=I
 if tag=='common':T=J[:,None]
 H=np.eye(T.shape[1])
 if tag=='aniso':H=np.diag([.4,.8,1.2,2])
 f=lambda z:H@z+.5*s*s*T.T@db(T@z)
 eq=root(f,np.zeros(T.shape[1]),tol=1e-12).x
 assert np.max(abs(f(eq)))<1e-10
 C=s*db(T@eq)[:,None]*T
 K=np.diag(b(T@eq))-C@np.linalg.solve(H+.5*s*s*b2*np.eye(len(eq)),C.T)
 if tag=='cancel':K+=s*s*P
 def stress(g):
    f=lambda z:H@z+.5*T.T@(g*g*db(T@z))
    z=root(f,eq,tol=1e-12).x
    if np.max(abs(f(z)))>1e-10:
        z=root(f,np.ones_like(eq)*1e-3,tol=1e-12).x
    assert np.max(abs(f(z)))<1e-10
    return g*b(T@z)+(.5*g*(P@(g*g)) if tag=='cancel' else 0)
 measured=np.stack([(stress(s+eps*x)-stress(s-eps*x))/(2*eps) for x in I],axis=1)
 return np.linalg.eigvalsh(K), np.linalg.norm(measured-K,2)
for tag in ['linear','exp','flat','aniso','full','common','cancel']:
 for s in ([.5,1.1,5.] if tag=='exp' else [.5,1.1]):
    v,e=case(tag,s,1e-5)
    _,e2=case(tag,s,5e-6)
    print(tag,s,*[f'{x:.7g}' for x in v],f'{e:.3g}',f'{e2:.3g}')
    assert max(e,e2)<1e-6
    assert (np.ptp(v)<1e-8)==(tag in ['flat','full','cancel'])
