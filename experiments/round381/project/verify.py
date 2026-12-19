import numpy as np,subprocess as sp,sys
rng=np.random.default_rng(381)
M=rng.normal(size=(35,35));M=M.T@M
avg=lambda x:x.mean(1,keepdims=True)
for c in [0,.5,1]:
 def F(q):
    h=q-avg(q)
    return q+.5*(q*q-c*(h*h-avg(h*h)))
 def energy(q):
    y=F(q).ravel()
    return .5*y@M@y
 def force(q):
    l=(M@F(q).ravel()).reshape(q.shape)
    z=(q-avg(q))*(l-avg(l))
    return (1+q)*l-c*(z-avg(z))
 errors=[]
 for i in range(100):
    q=rng.normal(size=(7,5))*.2
    h=rng.normal(size=q.shape); h/=np.linalg.norm(h)
    eps=.00001
    num=(energy(q+eps*h)-energy(q-eps*h))/(2*eps)
    errors.append(abs(num-(force(q)*h).sum()))
 print('coupling',c,'worst directional error',max(errors))
 assert max(errors)<1e-7
def traj(command):
 args=[160,20,.25,12,1,0,0,1.2,1.44,.5,25,0,.12,1,0]
 return np.loadtxt(sp.check_output(['./'+command,*map(str,args)]).splitlines())
a=traj('vary');b=traj('intervene')
print('zero intervention max error',abs(a-b).max(),'scaled',np.max(abs(a-b)/(1+abs(a))))
assert np.allclose(a,b,atol=1e-7,rtol=1e-7)
