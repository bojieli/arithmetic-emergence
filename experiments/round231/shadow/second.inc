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
