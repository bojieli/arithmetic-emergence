from common import *
def lowest(tag,k,init=None):
    A,g,pre,m=matrices(tag,k)
    v=init if init is not None else (np.ones(m)+0j)/np.sqrt(m)
    old=None
    for it in range(400):
        av=A(v)
        q=np.vdot(v,av).real
        r=av-q*v
        err=np.linalg.norm(r)
        if err<2e-8:break
        w=pre(r);w-=np.vdot(v,w)*v
        if old is not None:w-=np.vdot(old,w)*old
        w/=np.linalg.norm(w)
        x=np.stack([v,w] if old is None else [v,w,old])
        y=np.stack([av,A(w)] if old is None else [av,A(w),A(old)])
        K=x.conj()@y.T
        b=np.linalg.eigh(K)[1][:,0]
        nxt=b@x
        a=b[1:]@x[1:]
        old=(a-np.vdot(nxt,a)*nxt)
        old=old/np.linalg.norm(old)
        v=nxt
    return np.sqrt(q),g(v)/np.sqrt(q),abs(v.sum())**2/m,err,it,v
if __name__=='__main__':
 print('tag k phase group uniformpower residual it')
 for tag in ['tour','pal','cube']:
    for k in [.01,.1,.25,.4,.48,.8,1.,1.15,1.20,1.24,1.25,1.256,1.2566370614359172]:
        om,group,pow,err,it,v=lowest(tag,k)
        print(tag,k,om/k,group,pow,err,it,flush=True)
