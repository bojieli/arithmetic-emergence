from run import *
from cmath import exp as cexp
@lru_cache(None)
def cell(r,x,y):
    def op(n):
        a=cexp(1j*n*x);b=a.conjugate()
        m=[4-2*cos(n*(2*pi*r*i/5+y)) for i in range(5)]
        return lambda u:[m[i]*u[i]-a*u[(i+1)%5]-b*u[i-1] for i in range(5)]
    L=op(1)
    u=[1/sqrt(5)]*5
    for _ in range(500):
        w=[8*z-t for z,t in zip(u,L(u))]
        f=sqrt(sum(abs(z)**2 for z in w))
        if max(abs(z/f-t) for z,t in zip(w,u))<1e-14:break
        u=[z/f for z in w]
    else: raise ArithmeticError('unresolved transverse cell')
    def expect(w):return sum((z.conjugate()*t).real for z,t in zip(u,w))
    a=expect(L(u));w=op(4)(u);b=expect(w)
    return a,b,sqrt(sum(abs(t-b*z)**2 for z,t in zip(u,w)))
@lru_cache(None)
def carrier(r,s,speed,axis):
    k=k0*s*s;j=1+k0-k;h=.2*s
    ref=coeff(r,s,speed,1)
    g,v,c=[ref[i] for i in ('boost','v','c')]
    a,b={'X':(1.,0.),'XW':(sqrt(.5),sqrt(.5)),'W':(0.,1.)}[axis]
    def lam(x,w,y=0):
        return k*(cell(r,h*x,h*y)[0]+4*sin(.5*h*w)**2)+4*j*sum(sin(2.5*h*t)**2 for t in (x,w,y))
    def slopes(x,w,d):
        L=lam(x,w)
        def der(i,j,l=0):
            A,B=lam(x+d*i,w+d*j,d*l),lam(x-d*i,w-d*j,-d*l)
            return (A-B)/(2*d),(A+B-2*L)/d**2
        X,xx=der(1,0);W,ww=der(0,1)
        return X,W,xx,ww,(der(1,1)[1]-der(1,-1)[1])*.25,der(0,0,1)[1]
    def dyn(x,w,d):
        X,W,xx,ww,xw,yy=[(4*t-z)/3 for t,z in zip(slopes(x,w,d),slopes(x,w,2*d))]
        L=lam(x,w)
        u,t=[2+.04*(f[i]-L) for i in (0,1)]
        T=u*t-2;F=.5*(T*T-(u-t)**2)-1
        sn=sqrt((1-F)*(1+F))
        P=.04*(u+t)*T/(4*h*sn)
        Q=(-.04**2*(2*T+(u+t)**2)/(4*h)-F*4*h*P*P)/sn
        return P*X-v*a,P*W-v*b,P*xx+Q*X**2,P*ww+Q*W**2,P*xw+Q*X*W,P*yy
    x,w=[t*g*v*ref['rest']/c**2 for t in (a,b)]
    for i in range(16):
        gx,gw,A,C,B,Y=dyn(x,w,.002)
        if hypot(gx,gw)<2e-10:break
        det=A*C-B*B
        assert det>0 and A>0
        x,w=x-(C*gx-B*gw)/det,w-(A*gw-B*gx)/det
    else:raise ArithmeticError('unresolved velocity')
    fd=max(abs(y-z) for y,z in zip(dyn(x,w,.002),dyn(x,w,.004)))/Y
    m,n,l=1+(g-1)*a*a,1+(g-1)*b*b,(g-1)*a*b
    xx=m*m*A+2*l*m*B+l*l*C
    ww=l*l*A+2*l*n*B+n*n*C
    xw=l*(m*A+n*C)+(m*n+l*l)*B
    r0=hypot(.5*(xx-ww),xw)
    dx=(.5*(xx+ww)-r0)/Y-1;dz=(.5*(xx+ww)+r0)/Y-1
    assert min(dx,dz)>-1 and Y>0
    L=lam(x,w)
    u,t=[2+.04*(f[i]-L) for i in (0,1)]
    T=u*t-2;F=.5*(T*T-(u-t)**2)-1
    U,V,norm=cell(r,h*x,0)
    density=k*(.8*(U+4*sin(.5*h*w)**2)+.2*(V+4*sin(2*h*w)**2))
    alpha=.00008*density*(T*(e[0]*t+e[1]*u)-(u-t)*(e[0]-e[1]))/(4*h*sqrt((1-F)*(1+F)))
    return dict(axis=axis,r=r,eps=s,speed=speed,boost=g,v=v,p=[x,w],velocity_error=hypot(gx,gw),
                hessian_change=fd,D=Y/2,dx=dx,dz=dz,alpha=alpha,scalar=ref['scalar'],
                L1=U,L4=V,leak=norm,frequency=acos(F)/(4*h)-v*(x*a+w*b))
def solve(job):
    a,rest,match=job
    a=a.copy()
    D,alpha,g,B=[a[k] for k in ('D','alpha','boost','scalar')]
    R=4*pi*B*D/(alpha**2*g*rest['action'])
    phi=D/(alpha*R**2)
    beta=a['eps']**2*E6*phi**4*R**2/B
    tests=[(.02,3),(.02,6),(.01,6)]
    request=''.join('%s %s %s %s %s\n'%(beta,a['dx'],a['dz'],h,n) for h,n in tests)
    data=[list(map(float,ln.split())) for ln in subprocess.check_output([exe],input=request,text=True).splitlines()]
    assert len(data)==3 and all(z[0]<0 and abs(z[1]-1)<1e-7 and z[-1]<1e-8 for z in data)
    nu=-data[-1][0]*D/R**2
    a.update(fraction=rest['fraction'],beta=beta,peak=phi*data[-1][4],binding=nu,
        charge=g*alpha/rest['alpha'],free=g*a['frequency']/rest['frequency'],
        ratio=g*nu/rest['binding'],axial=match['dilation_ratio'],angular=data[0][0]/data[1][0]-1,
        radial=data[1][0]/data[2][0]-1,checks=data)
    return a
if __name__=='__main__':
    base=json.loads((root/'results.json').read_text())
    jobs=[]
    for a in base:
        if a['speed'] not in (.68,.9):continue
        rest=next(t for t in base if t['speed']==0 and all(t[z]==a[z] for z in ('fraction','r','eps')))
        for name in ('W','X','XW'):
            jobs.append((carrier(a['r'],a['eps'],a['speed'],name),rest,a))
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'triax'
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(root/'triax.cpp'),'-o',exe],check=True)
        with ThreadPoolExecutor(3) as pool:rows=list(pool.map(solve,jobs))
    for a in rows:
        if a['fraction']==1:print(a['axis'],*(round(a[k],8) for k in ('r','eps','speed','dx','dz','charge','ratio','axial','angular')))
    for k in ('velocity_error','hessian_change','angular','radial','peak','leak'):print(k,max(abs(a[k]) for a in rows))
    print('W mismatch',max(abs(a['ratio']-a['axial']) for a in rows if a['axis']=='W'))
    (root/'offaxis.json').write_text(json.dumps(rows,indent=1)+'\n')
