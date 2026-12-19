from decimal import Decimal as D, localcontext
from pathlib import Path
import json
def scale(a,u):return [a*x for x in u]
def add(u,v):return [x+y for x,y in zip(u,v)]
def sub(u,v):return [x-y for x,y in zip(u,v)]
def dot(u,v):return sum(x*y for x,y in zip(u,v))
def trial(n,strength,prec):
    with localcontext() as ctx:
        ctx.prec=prec
        n=D(n);h=D('.2')/n;t=D('.04');k0=D('.20890894205034952');k=k0/n**2;C=12*(1+k0)
        gamma=D(strength)
        f0=D('.2')*D('84.79318771573914').ln()-D('.8')
        f1=-f0/(1+t*f0)
        f=[f0,f1,f1,f0];e0=2/(2+t*f0);e=[e0,2-e0,2-e0,e0]
        kin=sum(1/(e[j]*e[j-1]) for j in range(4))/4
        pot=sum(a*a for a in e)/4
        root=D(5).sqrt()
        r=[D(0),(5-root)/2,(5+root)/2,(5+root)/2,(5-root)/2]
        def L(x,a):
            return [k*((2+(r[i] if a else 0))*u-x[i-1]-x[(i+1)%5]) for i,u in enumerate(x)]
        def T(x):return sub(x,scale(1/C,L(x,0)))
        def nonlinear(m,z):
            s=T(m);b=[a/(1+a*a).sqrt() for a in s]
            neutral=[];angular=[];U=D(0)
            for i in range(5):
                M=k*r[i]*z[i]**2/2
                B=2*k*r[i]*z[i]*b[i];G=D(0)
                for j in [i-1,(i+1)%5]:
                    M+=k*((s[i]-s[j])**2+(z[i]-z[j])**2/2)/2
                    w=k*(b[i]+b[j])
                    G+=w*(s[i]-s[j]);B+=w*(z[i]-z[j])
                angular.append(gamma*B)
                neutral.append(gamma*(M/(1+s[i]**2).sqrt()**3+G)-s[i]**5/n**4)
                U+=-gamma*b[i]*M+s[i]**6/(6*n**4)
            return U,T(neutral),angular
        def op(x,y,j,a):return sub(sub(scale(2+t*f[j],x),scale(t,L(x,a))),y)
        zero=[D(0)]*5
        def transfer(x,p,a):
            for j in range(4):x,p=op(x,p,j,a),x
            return x,p
        def free(x,p,a):
            ax,cx=transfer(x,zero,a);bx,dx=transfer(zero,x,a)
            ap,cp=transfer(p,zero,a);bp,dp=transfer(zero,p,a)
            s=add(cx,scale(D('.5'),sub(dp,ap)))+sub(scale(D('.5'),sub(dx,ax)),bp)
            # Y=(2I-tr(T))/4. Coefficients of Y(L), in increasing powers of L.
            u=[2+t*j for j in f]
            coeff=[D(1)]
            for v in u:coeff=[v*x-t*y for x,y in zip(coeff+[D(0)],[D(0)]+coeff)]
            coeff[0]+=2-sum(u[j]*u[j-1] for j in range(4))
            coeff[1]+=2*t*sum(u);coeff[2]-=4*t*t
            assert abs(coeff[0]-2)<D(10)**(5-prec)
            coeff=[-v/4 for v in coeff[1:]]
            assert sum(abs(c)*(8*k)**(j+1) for j,c in enumerate(coeff))<D('.31')
            def Y(v):
                acc=scale(coeff[-1],v)
                for c in coeff[-2::-1]:acc=add(scale(c,v),L(acc,a))
                return L(acc,a)
            v=x+p;total=dot(s,v)
            fac=sum(map(abs,v))*sum(map(abs,s))/(8*h*h)
            assert fac<D('1e12')
            for j in range(1,231):
                v=scale(D(2*j)/(2*j+1),Y(v[:5])+Y(v[5:]))
                total+=dot(s,v)
            return total/(8*h*h)
        def measures(m,z,p,q):
            EF=free(m,p,0)+free(z,q,1)/2
            mid=[scale(1/(2*e0),add(x,y)) for x,y in [(m,p),(z,q)]]
            U=n*n*sum(nonlinear(scale(a,mid[0]),scale(a,mid[1]))[0] for a in e)/4
            K=sum(w*dot(sub(y,x),sub(y,x))*e0**2/(2*h*h) for w,x,y in [(D(1),m,p),(D('.5'),z,q)])
            S=n*n*(dot(mid[0],L(mid[0],0))+dot(mid[1],L(mid[1],1))/2)/2
            def corrected(delta):
                def state(a,b):return a+b
                def prod(x,y):return dot(x[:5],y[:5])+dot(x[5:],y[5:])/2
                x=state(*mid)
                momentum=scale(e0/h,state(sub(m,p),sub(z,q)))
                weights=[1/(e[j]*e[j-1]) for j in range(4)]
                A=sum(weights)
                pos=[weights[0]/2+sum(weights[1:i+1]) for i in range(4)]
                def second(g):
                    def metric(u,v):
                        u0,u1=T(u[:5]),u[5:]
                        v0,v1=T(v[:5]),v[5:]
                        return [k*(r[i]*u1[i]*v1[i]+sum((u0[i]-u0[j])*(v0[i]-v0[j])+(u1[i]-u1[j])*(v1[i]-v1[j])/2 for j in (i-1,(i+1)%5)))/2 for i in range(5)]
                    a,b,c=metric(x,x),metric(x,momentum),metric(momentum,momentum)
                    v=D(0)
                    for s,t,xx,xp,pp in zip(T(x[:5]),T(momentum[:5]),a,b,c):
                        es=g*s
                        w=(1+es**2).sqrt()
                        b0=es/w;b1=1/w**3;b2=-3*es/w**5
                        v+=-gamma*n*n*g**2*((g*t)**2*b2*xx+4*g*b1*t*xp+2*b0*pp)+5*g**6*s**4*t**2/n**2
                    return v
                def grad(g,active):
                    u=scale(g,x)
                    _,gm,gz=nonlinear(u[:5],u[5:])
                    v=state(L(u[:5],0),L(u[5:],1))
                    return scale(n*n*g,sub(v,state(gm,gz)) if active else v)
                def gradient(active):
                    gs=[grad(g,active) for g in e]
                    total=[sum(vals) for vals in zip(*gs)]
                    return A*prod(total,total)/12-sum((pos[i]-pos[j])*prod(gs[i],gs[j])/2 for i in range(4) for j in range(i))
                Hess=sum((A*A/6-s*(A-s))*second(g)/2 for s,g in zip(pos,e))
                correction=(Hess+gradient(True)-gradient(False))*h*h/4
                return EF+U+correction
            return dict(centered=EF+U,improved=corrected(D('1e-20')))
        m=zero;p=zero
        z=[D('.22')+D('.03')*j for j in range(5)]
        q=[u-h*D('.09')*(-1)**j for j,u in enumerate(z)]
        start=measures(m,z,p,q)
        for j in range(4):
            _,F,G=nonlinear(m,z)
            m,z,p,q=add(op(m,p,j,0),scale(t,F)),add(op(z,q,j,1),scale(t,G)),m,z
        end=measures(m,z,p,q)
        return {key:end[key]-start[key] for key in end}

