from model import *
from scipy.optimize import minimize
d=np.load('polar.npz')
X=d['X'];p,e,m=np.moveaxis(d['Q'],1,0)
a,u,z=history(np.arange(0,1230.1,.5))
x0=np.eye(n)[0]
xbase=np.max(X[:,:,0],axis=1)
pbase=p[:,-1,0,0]
w=np.arange(4)
def evaluation(c):
 P=p@c@c;E=e@c@c;M=m@c@c
 return np.stack([P[:,-1],E[:,-1]/P[:,-1],np.mean(E[:,-121:]/P[:,-121:],axis=1),np.max(abs(M),axis=1)/P[:,-1],np.max(abs(X@c),axis=1)/xbase,np.max(abs(X[:,-121:]@c),axis=1)/width],axis=1)
# Use exact full-time extrema for all travel and acceleration constraints.
def calculate(y):
 c=y[:-1];t=y[-1]
 vals=[];grads=[]
 def add(v,g,d=0):
    vals.append(np.atleast_1d(v));grads.append(np.column_stack((np.atleast_2d(g),np.full(len(vals[-1]),d))))
 for b,lo,hi in [(u,.9801,1.0199),(a*45,0,.9999)]:
    j=np.argmax(abs(b@c));mx=abs(b[j]@c);g=b[j]*np.sign(b[j]@c)
    add(hi-mx,-g)
    if lo:add(mx-lo,g)
 for b,lo,hi in [(X/xbase[:,None,None],.9501,1.0499),(X[:,-121:]/width[:,None,None]/.003,0,.9999)]:
    v=b@c;ix=np.argmax(abs(v),axis=1);g=b[w,ix]*np.sign(v[w,ix,None])
    add(hi-g@c,-g)
    if lo:add(g@c-lo,g)
 dp=p[:,-121:]@c;P=dp@c;f=P[:,-1];df=dp[:,-1]
 add(f/pbase-.9501,2*df/pbase[:,None]);add(1.0499-f/pbase,-2*df/pbase[:,None])
 de=e[:,-121:]@c;E=de@c;r=E/P;dr=2*(de-r[:,:,None]*dp)/P[:,:,None]
 for v,g in [(r[:,-1],dr[:,-1]),(r.mean(1),dr.mean(1))]:
    add(t-v,-g,1);add(t+v,g,1)
 # Largest absolute error within each 20-time-unit subinterval.
 idx=np.arange(0,2701,40)
 dm=m@c;M=dm@c
 sel=idx+np.argmax(abs(np.pad(M,((0,0),(0,19)))).reshape(4,-1,40),axis=2)
 i=w[:,None];v=M[i,sel]/f[:,None]
 g=2*(dm[i,sel]-v[:,:,None]*df[:,None,:])/f[:,None,None]
 add((t-abs(v)).ravel(),(-g*np.sign(v[:,:,None])).reshape(-1,n),1)
 return np.concatenate(vals),np.vstack(grads)
def seed(k):
 rng=np.random.default_rng(k)
 return np.r_[x0+(rng.normal(size=n)*.12 if k else np.zeros(n)),.10]
if __name__=='__main__':
 best=1
 for k in range(12):
    y=seed(k)
    r=minimize(lambda y:y[-1],y,jac=lambda y:np.eye(n+1)[-1],method='SLSQP',constraints={'type':'ineq','fun':lambda y:calculate(y)[0],'jac':lambda y:calculate(y)[1]},options={'maxiter':150,'ftol':1e-10})
    c=r.x[:-1];v=min(calculate(r.x)[0]);print(k,r.success,r.nit,r.fun,v,c,flush=True)
    if r.fun<best and v> -1e-6:
        best=r.fun;np.savetxt('selected.txt',c)
        print(evaluation(c),flush=True)
