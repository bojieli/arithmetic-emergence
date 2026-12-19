from passage import *
def wave(x,u):
    y=np.arange(125)*tau/125
    return oriented(np.column_stack((x,np.cos(u[:,None]+y)+5)))
# Irregular observations include each target. Vary H with no change to calibration.
rng=np.random.default_rng(444)
theta=np.sort(np.r_[0.,np.arange(1,89)*tau/8,rng.uniform(.55,68,77)])
s=1.32
for H in [1.8,3.7,6.1]:
    obs=[]
    for g in [0.,G,-G]:
        u=theta+g*.41*theta**2
        x=s*u-g*(H+2*s*s)*theta**2/2
        p=wave(x,u)
        assert max(abs(p[1]-u))<1.e-10
        obs.append(p)
    q=estimate(obs,2,10,8,'paired')
    assert abs(q['H']-H)<1e-9
    print('input',H,'reconstructed',q['H'])
# Ordinal ambiguity when the largest gap is unrestricted.
a=wave(theta,theta)
b=wave(theta,theta+tau*np.arange(len(theta)))
assert max(abs(a[1]-b[1]))<1e-9
print('integer windings between observations are invisible')
