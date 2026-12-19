from optimize import *
def freq(k,t,r):
 d=np.expm1(1j*k)
 H=r*r*np.eye(4,dtype=complex)
 H[0,0]=np.dot(abs(d)**2,B+t)
 H[1:,0]=d*r*np.sqrt(t);H[0,1:]=H[1:,0].conj()
 return np.sqrt(np.linalg.eigvalsh(H)[[0,-1]])
def velocity(k,t,r):
 d=2*np.sin(k/2);D=np.linalg.norm(d)
 return np.array([np.cos(k/2)*d/D*grad(D/r,(d/D)**2,t,s) for s in [-1,1]])
def check(k,t,r):
 h=1e-5
 out=np.array([(freq(k+y,t,r)-freq(k-y,t,r))/(2*h) for y in np.eye(3)*h]).T
 return abs(out-velocity(k,t,r)).max()
rng=np.random.default_rng(1191)
err=0
for mu in mus[1:]:
 for r in [.1,.4,.5,.65,1]:
    for _ in range(20):
        k=rng.uniform(-np.pi,np.pi,3)
        t=.25*mu*rng.dirichlet(np.ones(3))
        err=max(err,check(k,t,r))
print('random gradient check 1300 cases, max abs error',err)
assert err<1e-7
t=.25*mus[-1]*np.array([1.,0,0])
r=.4
k=2*np.arcsin(r*1.97889*np.sqrt([.558414,.220793,.220793])/2)
print('witness k',k,'omega',freq(k,t,r),'grad',velocity(k,t,r),'speed',np.linalg.norm(velocity(k,t,r)[1]),'error',check(k,t,r))
assert check(k,t,r)<1e-7
for eps in [1e-2,1e-4,1e-6,1e-8]:
 d=np.array([eps,np.sqrt((r/c)**2-eps**2),0.])
 k=2*np.arcsin(d/2)
 print('near cone eps',eps,'gap',np.diff(freq(k,t,r))[0],'speeds',np.linalg.norm(velocity(k,t,r),axis=1))
