import model as m,math,cmath
m.dim=3
def beta(n):
    q=.2/(n*math.sqrt(3))
    a,b=q,.35
    for _ in range(60):
        k=(a+b)/2
        if sum(m.eig(p,n,1)[0] for p in [q,q,m.pi-k,m.pi+k-2*q])>2*m.pi:a=k
        else:b=k
    return k
def compute(n,q,k,g=.32):
    p=[q,q,k,-2*q-k]
    h=.2/n
    modes=[m.eig(t,n,1) for t in p]
    alpha=sum(v[0] for v in modes)
    def K(u,v):
        a,b,c=[m.symbols(x,n) for x in [u,v,u+v]]
        return g*a[2]*b[2]*c[2]*(a[0]+b[0]+c[0])
    def seq(k,F,x=0.,y=0.):
        values=[]
        for f,w in zip(m.f(1),F):
            values.append(x)
            x,y=(2+.04*(f-m.symbols(k,n)[0]))*x-y+.04*w,x
        return x,y,values
    def pair(i,j):
        t,u,X=modes[i];s,v,Y=modes[j]
        k=p[i]+p[j]
        r=cmath.exp(-1j*(t+s))
        f=[K(p[i],p[j])*a*b for a,b in zip(X,Y)]
        x,y,_=seq(k,f)
        a,b,c,d=m.transfer(k,n,1)
        det=(r-a)*(r-d)-b*c
        z=((r-d)*x+b*y)/det
        w=(c*x+(r-a)*y)/det
        return z,w,seq(k,f,z,w)[2]
    pairs={(i,j):pair(i,j) for i in range(4) for j in range(i+1,4)}
    D=[];W=[]
    for i in range(4):
        t,v,X=modes[i]
        F=[0.]*4
        for j in range(4):
            if i==j:continue
            k,l=[s for s in range(4) if s!=i and s!=j]
            F=[x+K(p[j],p[k]+p[l])*y*z for x,y,z in zip(F,modes[j][2],pairs[k,l][2])]
        x,y,_=seq(p[i],F)
        a,b,c,d=m.transfer(p[i],n,1)
        D.append(.5*t/(8*h*h*math.sin(t))*cmath.exp(-1j*t)*(2*c*x-2*b*v*y+(d-a)*(y+v*x)))
        W.append(-.5j*(t/4)*n*n*sum(x*y for x,y in zip(X,F)))
    return alpha-2*m.pi,sum(D),D,pairs,W
if __name__=='__main__':
 for n in [32,40,48,56,60,62,63,64]:
    q=.2/n/math.sqrt(3);k=m.pi-beta(n)
    d,C,D,Y,W=compute(n,q,k)
    print(n,d,C,[round(abs(u[0]),5) for u in Y.values()],max(abs(a-b) for a,b in zip(D,W)))
