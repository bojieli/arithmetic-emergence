import numpy as np,subprocess
rng=np.random.default_rng(976)
r=10**rng.uniform(-1,3,4000)
t=rng.uniform(-r,70+r)
x=np.stack([t,r],axis=1)
z=subprocess.check_output(['./check'],input=''.join(f'{a} {b}\n'for a,b in x),text=True)
z=np.fromstring(z,sep=' ').reshape(-1,4)
g,w=np.polynomial.legendre.leggauss(9)
a=np.maximum(-1,-t/r);b=np.minimum(1,(70-t)/r)
o=[]
for l,h,S in [(a,b,1),(b,1+0*b,0)]:
    u=(l+h)[:,None]/2+(h-l)[:,None]*g/2
    v=(t[:,None]+u*r[:,None])/70
    f=v**3*(10+v*(-15+6*v)) if S else np.ones_like(v)
    p=np.polynomial.legendre.legvander(u,6)[:,:,::2]
    o.append(np.einsum('ij,ijq,j,i,q->iq',f,p,w,(h-l)/4,[1,5,9,13]))
print('max errors by mode',np.max(abs(sum(o)-z),0))
assert np.max(abs(sum(o)-z))<1e-10
