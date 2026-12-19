"""Post-sweep, calculate the leading power-sum bias from initial data alone."""
from snapshot import *

def initial(state,perm):
    X,v,z,p=state
    m=len(X)//2
    x=np.broadcast_to(X,(4,4,len(X),n)).copy()
    x[:,:,m]+=(t[:,None,None]*b)[:,:,np.argsort(perm)]
    w=np.broadcast_to(v,x.shape)
    _,a,zd,pd=rhs((x,w,z,p))
    D=lambda v:(v[...,G[[0,2]]]-v[...,None,:])/np.sqrt(8)
    adj=lambda v:(v[...,0,rev[0]]+v[...,1,rev[1]]-v.sum(-2))/np.sqrt(8)
    grad=lambda v:2*(np.roll(v,-1,axis=2)-v)
    div=lambda v:2*(v-np.roll(v,1,axis=2))
    lap=lambda v:adj(D(v))
    g,u,r=map(grad,[x,w,a])
    Y=z+.5*D(g*g)
    Yd=zd+D(g*u)
    Ydd=1.6*pd+D(u*u+g*r)
    jerk=div(u*(.95+adj(Y))+g*adj(Yd))-.5*w*lap(x*x)-x*lap(x*w)
    snap=div(r*(.95+adj(Y))+2*u*adj(Yd)+g*adj(Ydd))-.5*a*lap(x*x)-2*w*lap(x*w)-x*lap(w*w+x*a)
    def project(f):return 16*127*np.einsum('i,ijk->jk',weights,f[:,:,m,:][:,:,perm])/(b*F)
    assert abs(project(jerk)).max()<1e-7
    assert abs(project(a)+4*powers-powers@(4*np.eye(n)-8*M[np.ix_(perm,perm)])).max()<1e-6
    return project(snap)/12

if __name__=='__main__':
    data=np.genfromtxt('answers.csv',delimiter=',',names=True)
    with contextlib.redirect_stdout(io.StringIO()):state=clock(8,1)
    leading=np.array([initial(state,p) for p in perms])
    cut=np.sqrt(.5/abs(leading).max(axis=(1,2)))
    print('cutoff range',cut.min(),cut.max())
    where=np.unravel_index(abs(leading).argmax(),leading.shape)
    print('largest leading bias (perm,code,detector) zero-based',where,leading[where])
    pred=lambda d:np.min((.5-d*d*abs(leading))*b)*F*d*d/(2032*512)
    ds=np.arange(.008,.015,.00001)
    d=ds[np.argmax([pred(d) for d in ds])]
    print('robust optimum at leading order',d,pred(d))
    for u in delays:
        z=data[(data['moving']==1)&(data['delay']==u)&(data['noise']==0)]
        error=abs(abs(leading).max(axis=(1,2))*u*u-z['error'])
        print('delay',u,'max discrepancy of extrema',max(error),'approximate radius',max(0,pred(u)))
    print('post hoc cutoff check')
    for d in [float(cut.min()*.99),float(cut.max()*1.01),float(d)]:
        scores=[score(measure(state,p,d),d,p) for p in perms]
        print(d,'exact',sum(s[0] for s in scores),'max bias',max(s[2] for s in scores),'minimum radius',max(0,min(s[3] for s in scores)))
