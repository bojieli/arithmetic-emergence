"""Radial fixed-charge log KG plus dynamical scalar. No third party modules."""
from pathlib import Path
import math,json
PI4=4*math.pi;alpha=.1
def solve(R,n,kappa,mode,scale=1.,check=False):
    C=1+(math.pi*mode/6)**2
    w0=math.sqrt(C+3*alpha)
    Q=w0*(math.pi/alpha)**1.5/PI4*scale
    h=R/n
    r=[(i+.5)*h for i in range(n)]
    b=[h*(t*t+h*h/12) for t in r]
    a=[h*(i+1)**2 for i in range(n)]
    def profile(src):
        mass=[];acc=0
        for s in src:acc+=s;mass.append(acc)
        u=[0.]*n;u[-1]=acc/r[-1]
        for i in reversed(range(n-1)):u[i]=u[i+1]+mass[i]/a[i]
        return u
    def data(f,g):
        N=[math.exp(-x) for x in g]
        B=[v/w for v,w in zip(b,N)]
        I=sum(v*x*x for v,x in zip(B,f));w=Q/I
        e=[.5*a[i]*(N[i]+N[i+1]) for i in range(n-1)]+[a[-1]*N[-1]]
        L=[0.]*n;J=[0.]*n;src=[0.]*n
        for i,x in enumerate(f):
            u=b[i]*N[i];d=C-2*alpha*math.log(x)
            a1=a[i-1] if i else 0.
            left=e[i-1] if i else 0.
            y=f[i+1] if i+1<n else 0.
            L[i]=left*(x-f[i-1])+e[i]*(x-y)+(u*d-w*w*B[i])*x
            J[i]=left+e[i]+u*(d-2*alpha)-w*w*B[i]
            src[i]=.5*(u*(d+alpha)+w*w*B[i])*x*x+N[i]*(.25*a1*(x-f[i-1])**2+(.25 if i+1<n else .5)*a[i]*(x-y)**2)
        return w,B,e,L,J,src
    def update(f,g):
        w,B,e,L,J,src=data(f,g)
        t=[f[i]*B[i] for i in range(n)]
        y=t.copy();x=[-u for u in L]
        # Solve tridiagonal block for Newton RHS and rank-one vector.
        for i in range(1,n):
            c=e[i-1]/J[i-1]
            J[i]-=c*e[i-1];x[i]+=c*x[i-1];y[i]+=c*y[i-1]
        x[-1]/=J[-1];y[-1]/=J[-1]
        for i in reversed(range(n-1)):
            x[i]=(x[i]+e[i]*x[i+1])/J[i];y[i]=(y[i]+e[i]*y[i+1])/J[i]
        coef=4*w**3/Q
        D=coef*sum(z*u for z,u in zip(t,x))/(1+coef*sum(z*u for z,u in zip(t,y)))
        dx=[u-D*v for u,v in zip(x,y)]
        step=min([1]+[-.7*f[i]/z for i,z in enumerate(dx) if z<0 and f[i]>1e-13])
        return [max(1e-80,u+step*v) for u,v in zip(f,dx)]
    def stability(f,g):
        # Sylvester inertia, fixed charge. H_reduced=A+u u^T.
        w,B,e,L,J,src=data(f,g);N=[math.exp(-x) for x in g]
        u=[];mat={}
        def add(i,j,value):
            i,j=sorted((i,j));mat[i,j]=mat.get((i,j),0)+value
        for i,x in enumerate(f):
            l=2*i;fac=w*math.sqrt(w/Q)*B[i]
            u.extend([2*x*fac,x*x*fac])
            add(l,l,J[i])
            add(l,l+1,-b[i]*N[i]*(C-2*alpha*math.log(x))*x-w*w*B[i]*x)
            add(l+1,l+1,src[i]-w*w*B[i]*x*x)
            if i+1<n:
                add(l,l+2,-e[i])
                add(l+1,l+1,a[i]/kappa);add(l+3,l+3,a[i]/kappa)
                add(l+1,l+3,-a[i]/kappa)
                for j in (i,i+1):
                    d=.5*a[i]*N[j]*(x-f[i+1])
                    add(l,2*j+1,-d);add(l+2,2*j+1,d)
            else:
                add(l,l+1,-a[i]*N[i]*x)
                add(l+1,l+1,r[i]/kappa)
        # Schur complement of [[A,u],[u^T,-1]] in both orders.
        def inertia(shift):
            M=mat.copy();y=u[:];d=-1.;negative=0;minpivot=1e200
            for l in range(2*n):
                z=M[l,l]-shift*b[l//2]
                minpivot=min(minpivot,abs(z))
                if z<0:negative+=1
                d-=y[l]**2/z
                for j in range(l+1,min(l+4,2*n)):
                    F=M.get((l,j),0)/z
                    y[j]-=F*y[l]
                    for k in range(j,min(l+4,2*n)):
                        M[j,k]=M.get((j,k),0)-F*M.get((l,k),0)
            return negative+int(d<0)-1,d,minpivot
        count,d,piv=inertia(0)
        low=0.;high=4.
        assert inertia(high)[0]>0
        for _ in range(32):
            middle=(low+high)/2
            if inertia(middle)[0]:high=middle
            else:low=middle
        def test(t):
            z=[val for x,y in zip(r,f) for val in (y*math.sin(x+t),math.cos(x*.7+t))]
            projected=sum(x*y for x,y in zip(z,u))**2+sum((1 if i==j else 2)*z[i]*z[j]*v for (i,j),v in mat.items())
            def energy(step):
                F=[x+step*y for x,y in zip(f,z[::2])]
                G=[x+step*y for x,y in zip(g,z[1::2])]
                return details(F,G)['total']/PI4
            eps=.0003
            diff=(energy(eps)+energy(-eps)-2*energy(0))/eps**2
            return abs(diff-projected)/abs(projected)
        return dict(negative=count,lowest=low,border=d,min_abs_pivot=piv,Hessian_FD=max(test(t) for t in [0.,1.,2.]))
    def details(f,g):
        w,B,e,L,J,src=data(f,g)
        M=PI4*sum(src)
        eg=PI4*(sum(a[i]*(g[i+1]-g[i])**2 for i in range(n-1))+r[-1]*g[-1]**2)/(2*kappa) if kappa else 0.
        gg=profile(src)
        rl=max(abs(x/v) for x,v in zip(L,b))
        rg=max(abs(y-kappa*x) for x,y in zip(gg,g))
        return dict(omega=w,central_sample=f[0],lapse=math.exp(-g[0]),matter=M,scalar=eg,total=M+eg,
            field_residual=rl,poisson_update=rg,gauss_error=abs(g[-1]*r[-1]-kappa*M/PI4),
            virial_error=abs(eg-PI4*sum(x*y for x,y in zip(g,src))/2),
            tail_coeff=g[-1]*r[-1],active_fraction=M/(M+eg),min_source=min(src))
    f=[math.exp(-.5*alpha*x*x) for x in r];g=[0.]*n
    for _ in range(6):f=update(f,g)
    f0=f[:]
    flat_src=data(f0,g)[-1]
    frozen=[kappa*x for x in profile(flat_src)]
    control=details(f0,frozen)
    flat=details(f0,g)
    test=f0[:]
    for _ in range(8):test=update(test,frozen)
    one_way=details(test,frozen)
    def width(f,g):
        return math.sqrt(sum(x*x*z*y*y*math.exp(v) for x,y,z,v in zip(r,f,b,g))/sum(y*y*z*math.exp(v) for y,z,v in zip(f,b,g)))
    for it in range(100):
        f=update(f,g)
        gg=[kappa*x for x in profile(data(f,g)[-1])]
        diff=max(abs(x-y) for x,y in zip(g,gg))
        g=gg
        if diff<1e-13 and it>6:break
    row=details(f,g)
    row.update(kappa=kappa,R=R,n=n,it=it+1,control=control)
    row.update(mode=mode,scale=scale,omega0=w0,Q=Q*PI4,ratio=row['omega']/flat['omega'],width=width(f,g),
         flat_omega=flat['omega'],flat_mass=flat['matter'],one_way=one_way,ratio_frozen=one_way['omega']/flat['omega'])
    if kappa and check:row['radial_hessian']=stability(f,g)
    return row
if __name__=='__main__':
    rows=[]
    for m in (0,1,3):
        for R,n in ((24,120),(24,240),(24,480),(32,640)):
            for k in (.00001,.0001,.001):
                t=solve(R,n,k,m,check=(R==32))
                rows.append(t)
                if R==32:print(m,k,t['ratio'],t['ratio_frozen'],t['lapse'],t['width'],t['total'],t['field_residual'],t['radial_hessian']['lowest'],t['radial_hessian']['Hessian_FD'])
                if R==32:
                    eps=1e-4
                    dE=(solve(R,n,k,m,1+eps)['total']-solve(R,n,k,m,1-eps)['total'])/(2*eps*t['Q'])
                    t['frequency_from_energy']=dE
                    t['binding']=t['flat_mass']-t['total']
                    t['leading_binding']=t['control']['scalar']
                    print('identity',dE/t['omega']-1,t['binding']/t['leading_binding'],t['scalar'],t['flat_mass'])
                    assert abs(dE/t['omega']-1)<1e-7 and t['radial_hessian']['negative']==0
                    assert t['radial_hessian']['Hessian_FD']<1e-6
                assert t['field_residual']<1e-8 and t['poisson_update']<1e-10
                assert t['gauss_error']<1e-10 and t['virial_error']<1e-9
                assert t['one_way']['field_residual']<1e-8
    for key in ('ratio','ratio_frozen','total','width'):
        for i in (0,3,6):
            print(key,i,max(abs(rows[j+i][key]-rows[j+i+3][key]) for base in (0,12,24) for j in range(base,base+3)))
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+chr(10))
