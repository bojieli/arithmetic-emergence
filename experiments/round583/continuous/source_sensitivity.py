from source_phase import *
def test(c,x,D,L,R):
    d,l,r,b,y,init,sigma,g,gp,gn,gt,cert=c.fit(x)
    u,v=(r+l)/2,(r-l)/2
    p=np.array([u.real,u.imag,v.real,v.imag])
    datum=1e6*np.diff(x,axis=0).ravel()
    z=c.Q.T@datum
    A=c.mat(d)
    fitted=A@c.feat(p)
    # Check restricted nonlinear response separation vs conservative affine relaxation
    def gap(t):
        M=c.mat(t)
        opt=least_squares(lambda w:M@c.feat(w)-fitted,p)
        return np.linalg.norm(opt.fun)/np.sqrt(datum.size)
    gminus,gplus=gap(d-1),gap(d+1)
    B=c.mat(D)
    true=np.array([((R+L)/2).real,((R+L)/2).imag,((R-L)/2).real,((R-L)/2).imag])
    w=c.Q@(B@c.feat(true))
    err=datum-w
    tangent=c.Q@((c.mat(D+.01)-c.mat(D-.01))@c.feat(true)/.02)
    nuisance=np.column_stack([(c.feat(true+h)-c.feat(true-h))*50 for h in .01*np.eye(4)])
    ans=np.linalg.lstsq(np.column_stack([tangent,c.Q@(B@nuisance)]),err,rcond=None)[0]
    return d-D,sigma,g,gp,gn,gt,cert,gminus/2,gplus/2,rms(err),ans[0],abs(d-D-ans[0])
def trials():
    for n,D in [('563',260),('566',260),('572',290),('566far',300)]:
        folder=Path(f'../../round{n[:3]}/compact')
        if n.endswith('far'):folder=folder/'far'
        x=np.load(folder/'blind.npz')['raw']
        cases=json.load(open(folder/'sealed.json'))['cases']
        for i,p in enumerate(cases):
            L,R=[complex(*p[k]) for k in ('left','right')]
            yield x[...,i],D,L,R
    for i in range(16):
        f=np.load(f'template{i}_0.npz')
        yield f['raw'][400:1081],270,f['left'].item(),f['right'].item()
if __name__=='__main__':
 c=Range()
 for x,D,L,R in trials():
    print(D,*test(c,x,D,L,R))
