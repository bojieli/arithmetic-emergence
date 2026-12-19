from modes import *
from pathlib import Path
import json
def test(r):
 n=r['n'];g=r['gamma'];P=r['horizon']
 q=2*m.pi*r['modes'][0][0]/r['N']
 k=2*m.pi*r['modes'][1][0]/r['N']
 model=Decomposition(n,q,k,g)
 a=2/(2+.04*m.f(1)[0]);e=[a,2-a,2-a,a]
 d=sum(1/(e[i]*e[i-1]) for i in range(4))/4
 def slope(x):
    L,D,T=m.symbols(x,n)
    theta=m.eig(x,n,1)[0]
    A,B,C,D0=1.,0.,0.,1.
    u,v,w,z=0.,0.,0.,0.
    for f,h in zip(m.f(1),e):
        r=2+.04*(f-L)
        dr=.08*g*T*T*L*h
        u,v,w,z=dr*A+r*u-w,dr*B+r*v-z,u,v
        A,B,C,D0=r*A-C,r*B-D0,A,B
    return -(u+z)/(2*math.sin(theta))
 G=0.;p=model.p
 A=[complex(v[3],v[4]) for v in r['modes'][:3]]
 for x,amp in zip([p[0],p[2],p[3]],A):
    L,D,T=m.symbols(x,n)
    X=m.eig(x,n,1)[2]
    G+=2*g*T*T*L*abs(amp)**2*sum(h*abs(y)**2 for y,h in zip(X,e))/4
 C,H=effective(model)
 F=.32*d*G*P**3/3
 phi=sum(slope(x) for x in p)*F
 beat=slope(2*q)*F-2*slope(q)*F
 def change(d,k):
    return sum(cmath.exp(-1j*d*P*(j+.5)/4096)*(cmath.exp(-1j*k*((j+.5)/4096)**3)-1) for j in range(4096))*P/4096
 net=C*change(model.delta,phi)
 for pair,t,eta,h,b in H:
    if not r['dress'] and abs(eta)<1e-4:
        i,j=pair
        w=phi+F*(t*slope(p[i]+p[j])-slope(p[i])-slope(p[j]))
        net-=h*change(eta,w)
 correction=(2*net*A[0]**2*A[1]*A[2]).real
 return dict(i=r['i'],phase=phi,beat=beat,old=r['forecast'][-1],estimate=r['forecast'][-1]+correction,correction=correction)
if __name__=='__main__':
 r=[test(z) for z in json.loads(Path('schedule.json').read_text())]
 Path('estimate.json').write_text(json.dumps(r,indent=2)+'\n')
 for x in r:print(x)
