import numpy as np
from floworig import orig,loop,drift
# For any common speed input c, rates are c^-6 times unit rates, as a numerical check
W=orig()
for c in [.8,1.,1.2]:
    e=1e-5
    jac=np.column_stack([(drift(np.sqrt(c*c+e*v),W)-drift(np.sqrt(c*c-e*v),W))/(2*e) for v in np.eye(3)])
    model=-(np.eye(3)-np.ones((3,1))@np.array([[1,2,2]])/5)*loop**2*171/32/6/c**6
    assert abs(model-jac).max()<5e-13
    print(c,'gap coefficient',loop**2*171/32/6/c**6,'max mismatch',abs(model-jac).max())
# Numerical general-speed extremum, swap and contraction tests
rng=np.random.default_rng(531)
mx=0
for i in range(256):
    c=np.exp(rng.uniform(-.5,.5,3))
    d=drift(c,W)
    assert d[c.argmax()]<0<d[c.argmin()]
    mx=max(mx,abs(d[[0,2,1]]-drift(c[[0,2,1]],W)).max())
print('256 controls, max swap error',mx)
