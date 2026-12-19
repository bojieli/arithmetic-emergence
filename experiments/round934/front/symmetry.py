from acoustic import *
v=lowest('tour',np.pi/period)[-1].reshape((125,N))
g=moves[3]
def shift(x):
    return np.roll(x,-25,axis=0)[:,np.argsort(g)]
assert (shift(tour)==tour).all()
assert np.allclose(M[g][:,g],M)
partner=np.exp(-2j*np.pi*np.arange(125)[:,None]/125)*v.conj()
for x in [v,partner]:
    z=np.vdot(x,shift(x))
    print(z,np.linalg.norm(z*x-shift(x)))
    assert np.linalg.norm(z*x-shift(x))<1e-8
