import numpy as np
def hessian(measure,n):
    def diff(h):
        x=np.eye(n)*h
        return (measure(1-x)-measure(1+x))/(2*h)
    return (4*diff(1/128)-diff(1/64))/3

def components(M):
    todo=set(range(len(M))); count=0
    while todo:
        count+=1
        queue=[todo.pop()]
        while queue:
            new=todo.intersection(np.flatnonzero(M[queue.pop()]<-.01))
            todo-=new
            queue.extend(new)
    return count

def rms(x): return np.mean(x*x)**.5

def classify(M,measure,v):
    errors=[]
    for e in [1/64,1/128]:
        X=1+v*e
        pred=-.5*X*(M@(X*X))
        errors.append(rms(measure(X)-pred))
    exponent=None if max(errors)<1e-11 else np.log2(errors[0]/errors[1])
    label='unknown'
    if exponent is None: label='orig' if components(M)==1 else 'plain'
    elif abs(exponent-2)<.2: label='rev'
    elif abs(exponent-3)<.2: label='edge'
    return label,errors,exponent

def propagate(X,local,h,dt):
    # Time-symmetric start with zero velocity
    def accel(a):
        return (np.roll(a,1,0)+np.roll(a,-1,0)-2*a)/h**2+local(a)
    prev=X
    cur=X+.5*dt**2*accel(X)
    for _ in range(round(2/dt)-1):
        prev,cur=cur,2*cur-prev+dt**2*accel(cur)
    return cur

def second_order(M,X,h,dt):
    def local(a):
        u,v=a[:,0],a[:,1]
        return np.stack([-u@M,-v@M-u*(u@M)-.5*(u*u)@M],axis=1)
    return propagate(np.stack([X,X*0],axis=1),local,h,dt)[:,1]
