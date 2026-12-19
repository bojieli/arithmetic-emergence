from prepare import *
from functools import lru_cache
import statistics as st
tau=math.tau;w=q*step
t,p,X=m.eig(w,n,1)
@lru_cache(None)
def pair(label):
    l=label*step;u=l+w
    a,_,U=m.eig(u,n,1);b,_,V=m.eig(l,n,1)
    r,s,d=(m.symbols(k,n) for k in (u,l,w))
    F=r[2]*s[2]*d[2]*(r[0]+s[0]+d[0])
    x,y=0j,0j
    for f,I,J in zip(m.f(1),U,V):
        x,y=(2+.04*(f-d[0]))*x-y+.04*F*I*J.conjugate(),x
    return (y-x*p.conjugate())/(p-p.conjugate()), (x*p-y)/(p-p.conjugate()), a-b
def geom(theta,P):
    if abs(theta)<1.e-16:return P
    return math.sin(.5*theta*P)/math.sin(.5*theta)*cmath.exp(-.5j*(P-1)*theta)
@lru_cache(None)
def unit(k,P):
    r,s,v=pair(k)
    return r*geom(v-t,P)*cmath.exp(-1j*(P-1)*t),s*geom(v+t,P)*cmath.exp(1j*(P-1)*t)
def pred(d,row,P):
    pts=[0j,0j]
    for l,u in zip(row[::2],row[1::2]):
        amp=d['gamma']*complex(*l[1:3]).conjugate()*complex(*u[1:3])
        for j,h in enumerate(unit(l[0],P)):pts[j]+=amp*h
    return pts
def energy(a):return sum(abs(z)**2 for z in a)*Q(q)
def project(x,y):
    return (y-x*p.conjugate())/(p-p.conjugate()),(x*p-y)/(p-p.conjugate())
def initial(row):return sum(Q(k)*(a*a+b*b) for k,a,b,_,_ in row)
def meanforce(d,row):
    x,y=0.,0.
    for i,f in enumerate(m.f(1)):
        F=0
        for k,a,b,_,_ in row:
            L,_,T=m.symbols(k*step,n)
            X=m.eig(k*step,n,1)[-1][i]
            F+=2*d['gamma']*L*T*T*(a*a+b*b)*abs(X)**2
        x,y=(2+.04*f)*x-y+.04*F,x
    return x,y
def mean(d,row,P):
    # At k=0 the free period matrix is I+J, with J^2=0.
    a,b,c,g=m.transfer(0,n,1)
    x,y=meanforce(d,row)
    return P*x+P*(P-1)/2*((a-1)*x+b*y),-b*P*P*(x-y)**2/(8*(.2/n)**2)
if __name__=='__main__':
    allrows=list(cases())
    out={}
    for i in range(8):
        z=[d for d in allrows if d['case']==i];d=z[0];row=d['rows'][0]
        P=32768
        q0=initial(row);v,M=mean(d,row,P)
        e=energy(pred(d,row,P))
        R=st.mean(energy(pred(u,r,P)) for u in z for r in u['rows'][2:])
        delta=[P*(pair(k)[2]-t) for k in tones(d['start'])]
        out[i]=dict(energy=q0,aligned=e,random_mean=R,contrast=e/R if R else None,aligned_fraction=e/q0,mean_position=v,mean_fraction=M/q0,detuning=[min(delta),max(delta)])
        print(i,*[f'{a:.5g}' for a in (q0,e,R,e/R if R else 0,e/q0,v,M/q0,min(delta),max(delta))])
    json.dump(out,open('forecast.json','w'),indent=2)
