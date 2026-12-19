from correction import *
def get(n):
    r=json.loads(Path(f'plan{n}.json').read_text())[0]
    g=r['gamma'];P=r['horizon'];step=2*m.pi/r['N']
    q,k,l=[w[0]*step for w in r['modes'][:3]]
    A,B,C=[complex(*w[3:5]) for w in r['modes'][:3]]
    theta,p,X=m.eig(2*q,n,1)
    def pair(x,y,amp):
        u,_,U=m.eig(x,n,1);v,_,V=m.eig(y,n,1)
        soft=x==y
        if not soft:
            U=[z.conjugate() for z in U];V=[z.conjugate() for z in V]
            u,v=-u,-v
        a,b,c=[m.symbols(z,n) for z in (x,y,2*q)]
        F=g*amp*a[2]*b[2]*c[2]*(a[0]+b[0]+c[0])
        z,w=0j,0j
        for f,s,t in zip(m.f(1),U,V):
            z,w=(2+.04*(f-c[0]))*z-w+.04*F*s*t,z
        positive=(w-p.conjugate()*z)/(p-p.conjugate())
        return positive*cmath.exp(1j*theta),math.remainder(u+v-theta,2*m.pi)
    soft,ds=pair(q,q,.5*A**2)
    high,dh=pair(-k,-l,(B*C).conjugate())
    return r,theta,p,soft,ds,high,dh
if __name__=='__main__':
    for n in (32,48,60):
        r,theta,p,S,ds,H,dh=get(n);P=r['horizon']
        print(n,P,ds*P,dh*P,S*P,H*P,H/S)
