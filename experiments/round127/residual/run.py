"""Physical miniature stencil with two periodic components; no spatial box."""
from pathlib import Path
from math import log,exp,sin,cos,pi,sqrt
from cmath import exp as expc
from functools import lru_cache
import json
base=Path(__file__).resolve().parent
cal=json.loads((base/'../../round126/scale/results.json').read_text())
K0=.20890894205034952
C=12*(1+K0)
A=84.79318771573914;B=35.209983648649875
fp=[.2*log(u)-.8 for u in (A,B,B,A)]
f=2/(2+.04*fp[0])
et=[f,2-f,2-f,f]
e=[v for v in et for i in range(5)]
E2=sum(v*v for v in et)/4
gamma=.001
origin=(0,0,0)
def inner(v,w):return sum(a.conjugate()*b for a,b in zip(v,w))
def proj(v,w):return inner(v,w)/inner(v,v)
def rms(x):return sqrt(sum(abs(t)**2 for t in x)/len(x))
def inverse(a):
    n=len(a)
    v=[x+[float(i==j) for j in range(n)] for i,x in enumerate(a)]
    for j in range(n):
        k=max(range(j,n),key=lambda i:abs(v[i][j]))
        v[j],v[k]=v[k],v[j]
        u=v[j][j];assert abs(u)>1e-6
        v[j]=[t/u for t in v[j]]
        for i in range(n):
            if i==j:continue
            u=v[i][j];v[i]=[t-u*z for t,z in zip(v[i],v[j])]
    return [x[n:] for x in v]
def plus(z,d):return (z[0]+d[0],z[1]+d[1],z[2]+d[2])
@lru_cache(None)
def radial(N,h):
    src=(base/'../../round125/dilute/radial.py').read_text()
    scope={}
    exec(src[:src.index(' K=sum(x*grad')]+' return a,b,mu,r\n',scope)
    a,b,mu,r=scope['solve'](N,5,h,lo=-11,hi=7)
    def interp(rho):
        assert r[1]<rho<r[-5]
        u=log(rho/r[0])/h
        j=int(u)-3
        p=q=0.
        for i in range(j,j+8):
            t=1.
            for k in range(j,j+8):
                if k!=i:t*=(u-k)/(i-k)
            p+=t*a[i];q+=t*b[i]
        return p,q
    return interp,mu
class Cell:
 def __init__(self,m,s,N,grid):
    self.N=N;self.s=s;self.m=m;self.grid=grid
    K=K0*s*s;H=1+K0-K
    self.sampler,mu=radial(N,grid)
    c=next(v for v in cal['coeff'] if v['m']==m and v['eps']==s)
    self.c=c
    self.R=c['R']/N
    self.F=c['F']*N*N
    self.aw=c['amp']*N*N
    self.chi=self.aw/sqrt(c['zeta'])
    self.domega=c['D']*mu/self.R**2
    self.omderiv=c['ax']/(s*s*(H+.04*K))
    self.carrier=expc(-.8j*s*c['omega'])
    self.phase=expc(-.8j*s*(c['omega']+self.domega))
    self.links=[]
    for axis in range(3):
        for step in (-1,1,-5,5):
            d=tuple(step if a==axis else 0 for a in range(3))
            self.links.append((d,K if abs(step)==1 else H,[i//5*5+(i+d[0])%5 for i in range(20)],
                    [expc(2j*pi*m*((i%5)*d[1]%5)/5) for i in range(20)]))
    l=c['lam']
    a,b,d,y=1.,0.,0.,1.
    for t in fp:
        q=2+.04*(t-l)
        a,b,d,y=q*a-d,q*b-y,a,b
    p=(self.carrier-a)/b
    x=[1.]*5
    for _ in range(180):
        z=[x[i-1]+x[(i+1)%5]+(4+2*cos(2*pi*m*i/5))*x[i] for i in range(5)]
        x=[v/z[0] for v in z]
    self.mode=[]
    v=1.
    for t in fp:
        self.mode.extend([u*v for u in x]);p,v=v,(2+.04*(t-l))*v-p
    self.solve_m=self.solver(e,1.,False)
    self.solve_c=self.solver(self.mode,self.carrier,True)
 def solver(self,vec,phase,charged):
    mat=[]
    for i in range(20):
        row=[0.]*20
        row[i]=-50-fp[i//5]
        row[(i-5)%20]=25/(phase if i<5 else 1.)
        row[(i+5)%20]=25*(phase if i>=15 else 1.)
        for d,w,idx,y in self.links:
            row[i]+=w;row[idx[i]]-=w*(y[i] if charged else 1.)
        row.append(vec[i])
        mat.append(row)
    mat.append([z.conjugate() for z in vec]+[0.])
    inv=inverse(mat)
    assert max(abs(sum(a*b for a,b in zip(row,vec))) for row in mat[:-1])<5e-13
    return lambda f:[-sum(u*y for u,y in zip(row,f)) for row in inv[:-1]]
 def point(self,rho,direction,steps=1,check=False):
    unit=sqrt(sum(z*z for z in direction))
    def profile(j):
        return self.sampler(sqrt(sum((rho*v/unit+.2*self.s*z/self.R)**2 for v,z in zip(direction,j))))
    @lru_cache(None)
    def fields(j,k):
        if k==0:
            a,b=profile(j)
            return [self.s*self.F*b*t for t in e],[self.s*self.chi*a*t for t in self.mode]
        y,z=fields(j,k-1);r,t=residual(j,k-1)
        return ([a+b for a,b in zip(y,self.solve_m(r))],[a+b for a,b in zip(z,self.solve_c(t))])
    @lru_cache(None)
    def S(j,k):
        x=fields(j,k)[0]
        L=[0.]*20
        for d,w,idx,_ in self.links:
            u=fields(plus(j,d),k)[0]
            for i in range(20):L[i]+=w*(x[i]-u[idx[i]])
        s=[v-a/C for v,a in zip(x,L)]
        r=[1/sqrt(self.s**2+v*v) for v in s]
        return s,[a*b for a,b in zip(s,r)],[self.s**2*a**3 for a in r]
    @lru_cache(None)
    def extra(j,k):
        s,b,bp=S(j,k)
        z=fields(j,k)[1]
        M=[0.]*20;Y=[0.]*20;X=[0j]*20
        for d,w,idx,phase in self.links:
            jj=plus(j,d)
            t,c,_=S(jj,k);u=fields(jj,k)[1]
            for i in range(20):
                h=idx[i];ds=s[i]-t[h];da=z[i]-phase[i]*u[h]
                M[i]+=.5*w*(ds*ds+.5*abs(da)**2)
                Y[i]+=w*(b[i]+c[h])*ds
                X[i]+=w*(b[i]+c[h])*da
        return [gamma*(a*b+c)-t**5 for a,b,c,t in zip(bp,M,Y,s)],X
    @lru_cache(None)
    def residual(j,k):
        x,y=fields(j,k)
        t,z=extra(j,k)
        def diff(v,ph,i):
            return 25*(v[(i+5)%20]*(ph if i>=15 else 1)+v[(i-5)%20]/(ph if i<5 else 1)-2*v[i])-fp[i//5]*v[i]
        r=[diff(x,1,i)-t[i] for i in range(20)]
        u=[diff(y,self.phase,i)-gamma*z[i] for i in range(20)]
        for d,w,idx,phase in self.links:
            jj=plus(j,d)
            m,v=fields(jj,k);a,_=extra(jj,k)
            for i in range(20):
                h=idx[i]
                r[i]+=w*(x[i]-m[h]+(t[i]-a[h])/C)
                u[i]+=w*(y[i]-phase[i]*v[h])
        return r,u
    a,b=profile(origin)
    alpha=self.c['alpha']
    ms=self.s**3*alpha*(self.aw*a)**2/E2
    cs=self.s*self.chi*a*abs(self.domega)/self.omderiv
    h=.001*rho
    der=(self.sampler(rho+h)[0]-self.sampler(rho-h)[0])/(2*h)
    sd=(self.sampler(rho+h)[0]-2*a+self.sampler(rho-h)[0])/h**2
    axis=(self.c['ax']-self.c['tr'])*((direction[2]/unit)**2-1/3)
    anis=-axis*(sd-der/rho)/a/(abs(self.domega)*self.R**2)
    out=[]
    for k in range(steps+1):
        x,y=fields(origin,k)
        x0,y0=fields(origin,0)
        R,U=residual(origin,k)
        out.append(dict(m_proj=proj(e,R)/ms,c_proj=abs(proj(self.mode,U))/cs,real=proj(self.mode,U).real/cs,imag=proj(self.mode,U).imag/cs,
          m_full=rms(R)/(ms*rms(e)),c_full=rms(U)/(cs*rms(self.mode)),c_abs=rms(U),
          m_abs=rms(R),dc=rms([i-j for i,j in zip(y,y0)])/rms(y0),dm=rms([i-j for i,j in zip(x,x0)])/rms(x0),
          tube=max(abs(i)+abs(j) for i,j in zip(x,y)),tick=.04*max(abs(i)+abs(j) for i,j in zip(R,U))))
    if check:
        # Direct stencil on five counter samples, with neither angular reduction nor projected data.
        @lru_cache(None)
        def real(j,i,z,n):
            h,k=divmod(n,4)
            x,y=fields(j,steps)
            return x[5*k+i]+(y[5*k+i]*self.phase**h*expc(2j*pi*z*self.m/5)).real
        def neighbors(j,i,z):
            for axis in range(3):
                for q in (-5,-1,1,5):
                    jj=list(j);jj[axis]+=q
                    rate=K0*self.s**2 if abs(q)==1 else 1+K0-K0*self.s**2
                    yield tuple(jj),(i+q*(axis==0))%5,(z+q*i*(axis==1))%5,rate
        @lru_cache(None)
        def mean(j,i,n):
            return sum(real(j,i,z,n) for z in range(5))/5
        @lru_cache(None)
        def ss(j,i,n):
            y=mean(j,i,n)
            return y-sum(w*(y-mean(h,k,n)) for h,k,q,w in neighbors(j,i,0))/C
        @lru_cache(None)
        def combined(j,i,n):
            s=ss(j,i,n);beta=s/sqrt(self.s**2+s*s)
            f=[]
            for z in range(5):
                val=real(j,i,z,n)-mean(j,i,n)+s
                m=t=0.
                for h,k,q,w in neighbors(j,i,z):
                    r=ss(h,k,n)
                    dv=val-real(h,k,q,n)+mean(h,k,n)-r
                    m+=.5*w*dv*dv
                    t+=w*(beta+r/sqrt(self.s**2+r*r))*dv
                f.append((gamma*(t+self.s**2*m/(self.s**2+s*s)**1.5)-s**5,gamma*t))
            return sum(r for r,t in f)/5,[t-sum(v for r,v in f)/5 for r,t in f]
        errs=[]
        for i in range(5):
            for n in range(4):
                neutral,charge=combined(origin,i,n)
                source=neutral-sum(w*(neutral-combined(h,k,n)[0]) for h,k,z,w in neighbors(origin,i,0))/C
                for z in range(5):
                    v=real(origin,i,z,n)
                    lap=sum(w*(v-real(h,k,q,n)) for h,k,q,w in neighbors(origin,i,z))
                    lhs=25*(real(origin,i,z,n+1)+real(origin,i,z,n-1)-2*v)+lap-fp[n]*v-source-charge[z]
                    rhs=R[5*n+i]+(U[5*n+i]*expc(2j*pi*z*self.m/5)).real
                    errs.append(abs(lhs-rhs))
        out[-1]['real_error']=max(errs)
    return dict(m=self.m,s=self.s,N=self.N,grid=self.grid,rho=rho,direction=direction,anis=anis,ms=ms,cs=cs,out=out)
def sweep():
    rows=[]
    for N in (1,.5,.25):
        for m,s in ((1,1),(2,1),(1,.125),(2,.125)):
            c=Cell(m,s,N,.005)
            for r in (1.,6.,12.,20.):
                for d in ((1,0,0),(0,0,1),(1,1,1)):
                    rows.append(c.point(r,d,1))
            print(N,m,s,max(z['out'][-1]['c_proj'] for z in rows[-12:]),flush=True)
    for h in (.01,.0025):
        c=Cell(1,1,1,h)
        for r in (1.,6.,12.,20.):
            for d in ((1,0,0),(0,0,1),(1,1,1)):
                rows.append(c.point(r,d,1))
    for m,s,N in ((1,1,1),(2,1,1),(1,.125,.25)):
        rows.append(Cell(m,s,N,.005).point(6.,(1,0,0),2,True))
    (base/'results.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':sweep()
