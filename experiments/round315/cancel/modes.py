from decomposition import *
def effective(model):
    values=[]
    for pair,tau,eta,H in model.terms:
        i,j=pair;w=model.p[i]+model.p[j]
        rest=tuple(k for k in range(4) if k not in pair)
        v,u,_=model.corrections[rest]
        A,t,z,f,g=model.free[pair]
        x=f if tau==1 else g
        y=x*(z if tau==1 else z.conjugate())
        a,b,c,e=m.transfer(w,model.n,1)
        B=.5*t/(8*(.2/model.n)**2*math.sin(t))*(2*c*x*v-2*b*y*u+(e-a)*(x*u+v*y))
        if model.delta==0 and pair in ((0,1),(2,3)):
            slow=model.free[0,1][1]-model.free[0,1][0]
            if pair==(0,1) and tau==1:eta=slow
            if pair==(2,3) and tau==-1:eta=-slow
        values.append((pair,tau,eta,H+B*(cmath.exp(-1j*eta)-1),B))
    U=sum(v[4] for v in values)/2
    C=model.alt+U*(cmath.exp(-1j*model.delta)-1)
    return C,values
def sinc(x):return math.sin(x)/x if x else 1.
def setup(n):
    q=.2/n/math.sqrt(3)
    model=Decomposition(n,q,m.pi-beta(n),.32,True)
    C,T=effective(model)
    p=next(w for w in T if w[0]==(0,1) and w[1]==1)
    v=next(w for w in T if w[0]==(2,3) and w[1]==-1)
    other=[w for w in T if w!=p and w!=v]
    def bound(P):
        return abs(p[3]/C+(v[3]/C).conjugate()-1)+abs(p[2])/2+sum(abs(h/C)*min(1.,1/(P*abs(math.sin(d/2)))) for _,_,d,h,B in other)
    def val(P):
        return 1-sum((h/C*geom(d,P)).real/P for _,_,d,h,B in T)
    return p[2],bound,val,C,T,model
if __name__=='__main__':
 for n in (32,40,48,56,60,62):
    d,b,v,C,T,model=setup(n)
    print(n,d,b(1),b(1e5),v(1<<17),1-sinc(d*(1<<17)),sum(abs(h/C)/abs(math.sin(a/2)) for _,_,a,h,_ in T))
    if n==32:
        for r,t,k,w,z in T:print(r,t,k,w/C)
