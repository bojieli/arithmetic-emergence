from math import *
from cmath import exp,phase
from bisect import bisect_left
from fractions import Fraction
import json
from array import array
from eig import solve,put
K=.20890894205034952;B=1+K
eta=1+.04*(.2*log(84.79318771573914)-.8)
m=2+eta+1/eta
Q0=2*m*(m-2);Q1=-2*m-(m-2)*(m+2);Q2=2*m
bt=(Q1/Q0+Q0/12)/25;ct=(Q2/Q0+Q1/6+Q0**2/90)/625
z=((1+1/eta)/2)**2*(1+eta*eta)/2
mass2=z*K*(5-sqrt(5))/2;c2=z*B
nodes=range(-3,4)
weights=[prod((Fraction(1,5)-j)/(i-j)for j in nodes if j!=i)for i in nodes]
for a in range(7):assert sum(i**a*x for i,x in zip(nodes,weights))==Fraction(1,5)**a
def primitive(b,law):
    if law!='R344':return exp(1j*b)
    return sum(float(x)*exp(1j*b*(1-5*i))for i,x in zip(nodes,weights))
def wp(b,k,law):
    u=4*sin(2.5*b)**2
    if law=='R344':return B*u*(1+u/12+u*u/90)
    J=B-k
    if law=='R340':J+=24*k/25*(1-(1-cos(2.5*b)**8)**3)
    return J*u
def eigen(x,y,law):
    a=array('d',[0])*50
    f=primitive(x,law);g=primitive(y,law)
    for j in range(5):
        put(a,5,j,j,2*(f*exp(-4j*pi*j/5)).real)
        put(a,5,j,(j+1)%5,g)
        put(a,5,j,(j-1)%5,g.conjugate())
    raw=list(a)
    roots,basis=solve(a,5,True)
    chi=[1]+[(sqrt(5)-1)/4]*4
    norm=fsum(v*v for v in chi)
    weights=[];point=[]
    for root,v in zip(roots,basis):
        assert max(abs(sum(complex(*raw[2*(5*j+i):2*(5*j+i)+2])*v[j]for j in range(5))-root*v[i])for i in range(5))<2e-13
        b=sum(u.conjugate()*t for u,t in zip(v,chi))
        point.append(b*v[0])
        weights.append(b*fsum(cos(i*x)for i in range(-2,3))/5*sum(v[i]*chi[i]*exp(1j*y*i)for i in range(-2,3))/norm)
    assert abs(sum(point)-1)<1e-13
    return roots,weights,point
def frequency(Y,d,law):
    h=.2/d;g=(1.,eta,eta,1.)
    if law=='R344':Y=Y-bt*Y**2+(2*bt**2-ct)*Y**3-.00004*Y**4
    a,b,c,e=1.,0.,0.,1.
    for j in range(4):
        k=h*Y*d*d*g[j]**2;t=h/(g[j]*g[(j+1)%4])
        c-=k*a;e-=k*b;a+=t*c;b+=t*e
    assert abs((a+e)/2)<1 and b>0
    return acos((a+e)/2)/(4*h)
def build(d,L,law):
    M=L//5;P=tau/L;k=K/d**2;h=.2/d
    terms=[]
    for i in range(M+1):
        for j in range(i,M+1):
            if 25*(i*i+j*j)>L*L:continue
            # Sum all signs and both orientations. Projection need not respect x-y interchange.
            shells=sorted(set((s*a,t*b)for a,b in [(i,j),(j,i)]for s in (1,-1)for t in (1,-1)))
            x,y=i*h*P,j*h*P;roots=None;bank=[0j]*5;points=[0j]*5
            for r,s in shells:
                v,w,point=eigen(r*h*P,s*h*P,law)
                if roots is not None:assert max(abs(a-b)for a,b in zip(roots,v))<1.e-12
                else:roots=v
                for t,b in enumerate(w):bank[t]+=b;points[t]+=point[t]
            if i==j==0:assert abs(roots[-1]-(3+sqrt(5))/2)<1e-13 and abs(bank[-1]-1)<1e-13
            for w in range(M+1):
                p2=P*P*(i*i+j*j+w*w)
                if p2>(tau/5)**2+1e-13:continue
                b=w*h*P
                Y=wp(x,k,law)+wp(y,k,law)+wp(b,k,law)+k*(6-2*primitive(b,law).real)
                freq=[frequency(Y-k*root,d,law)for root in roots]
                base=sqrt(mass2+c2*p2)
                terms.append((p2,base,1 if w==0 else 2,len(shells),freq,bank,points))
    assert sum(t[2]*t[3]for t in terms)==sum(25*(i*i+j*j+k*k)<=L*L for i in range(-M,M+1)for j in range(-M,M+1)for k in range(-M,M+1))
    return terms
def evaluate(terms,sigma):
    times=range(80,201)
    fields={k:[0j]*121 for k in ('ideal','principal','projected','point')}
    for p2,base,mult,n,freq,bank,points in terms:
        scale=mult*exp(-.5*p2/sigma**2).real
        for name,w,amp in [('ideal',base,n),('principal',freq[-1],n)]+[('projected',v,a)for v,a in zip(freq,bank)]+[('point',v,a)for v,a in zip(freq,points)]:
            x=scale*amp*exp(6.35j*w);step=exp(-.1j*w)
            out=fields[name]
            for j in range(121):out[j]+=x;x*=step
    def phase_curve(v):
        a=[0.]
        for x,y in zip(v,v[1:]):
            p=phase(x/y)
            assert 0<p<pi
            a.append(a[-1]+p)
        return a
    ref=phase_curve(fields['ideal']);out={}
    for label,u in fields.items():
        t=phase_curve(u)
        discrepancy=[]
        for j in range(20,106):
            value=t[j]-t[20]+ref[20];i=bisect_left(ref,value)
            assert 0<i<len(ref)
            discrepancy.append(.1*(i-1+(value-ref[i-1])/(ref[i]-ref[i-1])-j))
        raw=max(abs(u[j]/u[63]-fields['ideal'][j]/fields['ideal'][63])for j in range(20,106))
        out[label]=dict(max_age=max(map(abs,discrepancy)),final_phase=t[105]-t[20]-ref[105]+ref[20],raw=raw)
    return out
if __name__=='__main__':
    results=[]
    for d in (2,4,6,8):
        for L in (36,60):
            for law in ('original','R340','R344'):
                q=build(d,L,law)
                row=dict(d=d,L=L,law=law,max_frequency=max(abs(t[1]-t[4][-1])for t in q),gap=q[0][4][-1],cases={})
                for width in (.30,.45,.70):row['cases'][width]=evaluate(q,width)
                print(d,L,law,row['max_frequency'],row['cases'][.45]['principal']['max_age'],row['cases'][.45]['projected']['max_age'],flush=True)
                results.append(row)
    with open('results.json','w')as f:json.dump(results,f,indent=1,allow_nan=False)
