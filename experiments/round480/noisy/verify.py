from observe import *
arr=np.load('train32.npz')
d=np.load('basis.npz')
# independent directional finite-difference checks on both base and perturbed
for a in [np.zeros(31),truth]:
    j=sim(1,a,32,True)[...,1:]
    v=rng.normal(size=31)
    v/=np.linalg.norm(v)
    for h in [1e-4,1e-5,1e-6]:
        central=(sim(1,a+h*v)[...,0]-sim(1,a-h*v)[...,0])/(2*h)
        print('tangent err',np.linalg.norm(a),h,np.linalg.norm(central-j@v)/np.linalg.norm(central))
print('graph checks',d['nb'][0],d['S'][0])
