from trial import *
def top(P,n=72,z=32,td=(4.95,4.05)):
    data=leg(n,0,P);q=leg(z,0,4)
    w=[hypot(mass,speed*x) for x,b in data]
    B=[[sqrt(2*d*b/pi)*sin(r*x) for r,d in q]for x,b in data]
    A=array('d',[0.])*(2*n*n)
    for i,y in enumerate(B):
        for j in range(i+1):
            v=sum(x*t for x,t in zip(y,B[j]))*sum(cos(a*(w[i]-w[j]))for a in td)/len(td)
            put(A,n,j,i,v)
    roots,vec=solve(A,n,True);f=vec[-1];Q=sum(a*abs(t)**2 for a,t in zip(w,f))
    def score(t):
        u=[a*exp(-1j*b*t)for a,b in zip(f,w)]
        I=J=0
        for row in zip(*B):
            y=[s*q for s,q in zip(row,u)]
            phi=sum(y)
            I+=abs(phi)**2;J+=(phi.conjugate()*sum(r*s for r,s in zip(w,y))).real
        return [I,J/Q]
    print(P,td,roots[-1],*[(t,*[round(v,6)for v in score(t)])for t in (0,2,4.05,4.95,5.5,34.35)])
for p in (tau/5,1.885,2.18):
    for td in ((4.95,4.05),(4.95,),(0,2,4.95,4.95)):
        top(p,td=td)
