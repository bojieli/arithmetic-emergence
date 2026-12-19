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
            return dict(free=EF,instant=EF+n*n*nonlinear(m,z)[0],centered=EF+U,averaged=kin*K+pot*S+U,neutral=free(m,p,0),potential=U)
        m=zero;p=zero
        z=[D('.22')+D('.03')*j for j in range(5)]
        q=[u-h*D('.09')*(-1)**j for j,u in enumerate(z)]
        start=measures(m,z,p,q)
        for j in range(4):
            _,F,G=nonlinear(m,z)
            m,z,p,q=add(op(m,p,j,0),scale(t,F)),add(op(z,q,j,1),scale(t,G)),m,z
        end=measures(m,z,p,q)
        return {key:end[key]-start[key] for key in end}
def run():
    records=[]
    for n in [1,2,4,8,16,32]:
        for gamma in ['0','.032']:
            a=trial(n,gamma,60);b=trial(n,gamma,100)
            error=max(abs(a[k]-b[k]) for k in a)
            assert error<D('1e-40')
            if gamma=='0':assert max(abs(a[k]) for k in ('free','instant','centered'))<D('1e-45')
            else:assert min(abs(b[k]) for k in ('free','instant','centered','averaged'))>max(D('1e-30'),D('1e8')*error)
            records.append(dict(n=n,gamma=gamma,error=str(error),change={k:str(v) for k,v in b.items()}))
            print(n,gamma,*(format(v,'.6e') for v in b.values()),format(error,'.2e'),flush=True)
    out=dict(records=records,tail_bound=str(D('1e12')*D('.31')**231/D('.69')))
    Path('exact.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()
