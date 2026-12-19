from pathlib import Path
s=Path('agefn.py').read_text()
s=s.replace('T=cumulative_trapezoid(u,A,initial=0)','T=integrate(u,A)').replace('oracle=cumulative_trapezoid(c,A,initial=0)','oracle=integrate(c,A)').replace('supplied=cumulative_trapezoid(b,t,initial=0)','supplied=integrate(b,t)')
s+="""
def integrate(y,x):
    # degree 4 one-sided interval integral. subtract left value before applying
    # weights to preserve the constant input exactly. first three gaps are trapezoids.
    h=np.diff(x)
    val=h*(y[1:]+y[:-1])*.5
    j=np.arange(4,len(x))[:,None]-np.arange(5)
    u=(x[j]-x[j[:,1:2]])/h[3:,None]
    a,w=np.polynomial.legendre.leggauss(3)
    b=u[:,:,None]-u[:,None,:]
    r=np.arange(5)
    b[:,r,r]=1
    s=0
    for g,l in zip((1+a)/2,w/2):
        t=(g-u)[:,None,:]/b
        t[:,r,r]=1
        s+=l*t.prod(2)
    dy=y[j]-y[j[:,1:2]]
    val[3:]=h[3:]*(y[3:-1]+(s*dy).sum(1))
    return np.r_[0,val.cumsum()]
"""
Path('quadfn.py').write_text(s)
for name in ['agefrac','agechirp','ages']:
    s=Path(name+'.py').read_text().replace('from agefn','from quadfn').replace("'age_","'quad_")
    Path(name+'_q.py').write_text(s)
