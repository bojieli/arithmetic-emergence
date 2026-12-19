from laws import *
def evaluation(law):
    d=block(law,0).real;B=block(law,4);I=np.eye(25);mu=m*m
    G=d+2*mu*I;H=B/2+mu*I
    K=.5*(d-G@np.linalg.pinv(d)@G)
    L=.25*B-H@np.linalg.solve(B-4*mu*I,H)
    def apply(c):
        a=c@basis[law][:,::5]/np.sqrt(2)
        b=abs(a)**2;g=a*a
        return (((b@K)*b).sum(1)+((g.conj()@L)*g).sum(1)).real/25
    return apply
rng=np.random.default_rng(669)
f=np.exp(2j*np.pi*rng.random((10000,5)));f[:,0]=1
for h in 'nbs':
    test=evaluation(h)
    sel,pair=dirs['sel'],dirs['pair']
    d=test(sel[None,:])-test(pair[None,:])
    assert abs(d[0]-quartic(h,sel)+quartic(h,pair))<1.e-12
    phase=np.exp(2j*np.pi*np.arange(5)[:,None]*np.arange(5)/5)
    assert abs(test(sel*phase)-test(pair*phase)-d).max()<1.e-12
    alt=test(sel*f)-test(pair*f)
    print(h,'raw',d[0],'phase reassignments higher sel',np.mean(alt>0),'quantiles',np.quantile(alt,[.05,.5,.95]))
