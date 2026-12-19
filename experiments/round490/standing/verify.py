import numpy as np
x,y,z=np.indices((5,5,5))
id=lambda x,y,z: (x%5)*25+(y%5)*5+z%5
R=id(-x,y,-z).ravel()
U=np.eye(125)[R]
M=np.eye(125)*6
for j in [-1,1]:
 for q in (id(x+j,y,z),id(x,y+j,z+j*x),id(x,y,z)):
    M[np.arange(125),q.ravel()]-=1
M/=8
assert np.array_equal(U@M,M@U)
u=np.array([1.9021130325903068]+[.5877852522924738]*4)
psi=(u[x]*np.cos(4*np.pi*z/5)).ravel()
odd=(u[x]*np.sin(4*np.pi*z/5)*np.cos(2*np.pi*y/5)).ravel()
even=(u[x]*np.cos(4*np.pi*z/5)*np.cos(2*np.pi*y/5)).ravel()
neutral=(np.cos(2*np.pi*y/5)).ravel()
assert np.linalg.norm(psi[R]-psi)<1e-13
assert np.linalg.norm(odd[R]+odd)<1e-13
assert np.linalg.norm(even[R]-even)<1e-13
assert np.linalg.norm(neutral[R]-neutral)<1e-13
def H(X):
 return X[:,None]*M*X[None,:]+np.diag(M@(X**2)/2)
def grad(X):
 return X*(M@(X**2))/2
for amp in [1e-5,.01,.08]:
 X=1+amp*psi; B=H(X)
 print('amp',amp,'commutator %.3g'%np.linalg.norm(U@B-B@U))
 for name,v in [('even',even),('odd',odd)]:
    overlap=neutral@B@v/(neutral@neutral)
    delta=1e-5
    fd=neutral@(grad(X+delta*v)-grad(X-delta*v))/(neutral@neutral)/(2*delta)
    print(name,'projected H %.9g; fd %.9g'%(overlap,fd))
    assert abs(fd-overlap)<1e-10
    if name=='even':
        mu=(5-np.sqrt(5))/16
        assert abs(overlap/amp-(mu+even@M@even/(neutral@neutral)))<1e-8
