from symbol import *
def slope():
    # Taylor coefficients of trace of the four-step temporal transfer.
    a,b,c,d=[1.,0.,0.],[0.]*3,[0.]*3,[1.,0.,0.]
    for u in f:
        def nextpoly(x,y):
            return [(2+.04*u)*v-w-.04*t for v,w,t in zip(x,y,[0]+x)]
        a,b,c,d=nextpoly(a,c),nextpoly(b,d),a,b
    t=[x+y for x,y in zip(a,d)]
    A=-t[1];B=A*A/12-t[2]
    return dict(trace=t,A=A,B=B,linear=B/A)
def point(l):
    theta,z,_,derivative=matrix(l,1,l)
    m=0.;x,y=1,z
    for u in f:
        m+=abs(x)**2/4
        x,y=(2+.04*(u-l))*x-y,x
    direct=.16*l*m/(theta*z.imag)
    predicted=2*l*derivative/theta
    return dict(lam=l,ratio=direct,predicted=predicted,difference=abs(predicted-direct),boundary=abs(x-cmath.exp(-1j*theta)))
def compare():
    s=slope()
    values=[point(C*j/10000) for j in range(1,10001)]
    small=[point(x) for x in (.001,.01,.1,1,4,8,12,C)]
    return dict(**s,max_diff=max(p['difference'] for p in values),max_boundary=max(p['boundary'] for p in values),
        span=[min(p['ratio'] for p in values),max(p['ratio'] for p in values)],examples=small)
if __name__=='__main__':
    z=compare();print(z)
    Path('identity.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
