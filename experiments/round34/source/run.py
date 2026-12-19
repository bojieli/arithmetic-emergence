"""Matter and Maxwell stress balance for a localized logarithmic rotor."""
import json,math as m,random
from pathlib import Path
a=.1
e2=.1
I=range(3)
def dot(u,v):return sum(x*y for x,y in zip(u,v))
def prod(x,y):return (x.conjugate()*y).real
def cross(u,v):return [u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in I]
def H(t):
    if t<.1:return m.fsum((-t)**i/(m.factorial(i)*(3+2*i)) for i in range(16))
    return (m.sqrt(m.pi)*m.erf(m.sqrt(t))/(4*m.sqrt(t))-.5*m.exp(-t))/t
def prepare(r,v,axis):
    B=m.pi*r/6
    C=1+B*B
    beta=(a+m.hypot(a,B))/2
    w=m.sqrt(C+2*beta+a)
    G=1/m.sqrt(1-v*v)
    widths=[beta,beta,a]
    widths[axis]*=G*G
    mag=[0,0,B]
    def data(pos):
        x,y,z=pos
        t=dot(widths,[u*u for u in pos])
        f=m.exp(-.5*t)
        d=[complex(-widths[j]*pos[j],[-B*y/2,B*x/2,0][j]-G*w*v*(j==axis)) for j in I]
        q=G*w*f*f
        J=[-p.imag*f*f for p in d]
        ut=complex(widths[axis]*v*pos[axis],G*w)
        utt=sum(x*x for x in d)-sum(widths)-C-a*t
        grad2=sum(abs(p)**2 for p in d)
        L=.5*(abs(ut)**2-grad2-(C+a+a*t))*f*f
        energy=abs(ut)**2*f*f-L
        P=[-prod(ut,p)*f*f for p in d]
        stress=[[prod(d[i],d[j])*f*f+(i==j)*L for j in I] for i in I]
        E=[e2*G*w*s*H(t) for s in pos]
        T=[[(-E[i]*E[j]-mag[i]*mag[j]+.5*(i==j)*(dot(E,E)+B*B))/e2 for j in I] for i in I]
        S=[s/e2 for s in cross(E,mag)]
        return dict(d=d,t=t,ut=ut,utt=utt,f=f,J=J,q=q,E=E,stress=stress,P=P,T=T,S=S,energy=energy)
    def at(pos,h,dynamic):
        D=data(pos)
        E=D['E'] if dynamic else [0.]*3
        J,q=D['J'],D['q']
        f2=D['f']**2
        ut=D['ut']
        Dt=[p*ut+v*widths[axis]*(i==axis)-1j*E[i] for i,p in enumerate(D['d'])]
        Et=[-e2*j for j in J]
        # Independent finite differences for stress divergences and Faraday law.
        def diff(j):
            pos1=list(pos);pos2=list(pos)
            pos1[j]+=h;pos2[j]-=h
            l,r=data(pos1),data(pos2)
            return lambda key,i=None:(l[key][j]-r[key][j])/(2*h) if i==None else (l[key][j][i]-r[key][j][i])/(2*h),[(x-y)/(2*h) for x,y in zip(l['E'],r['E'])]
        der,DE=zip(*(diff(j) for j in I))
        Bt=[DE[i-1][i-2]-DE[i-2][i-1] for i in I]
        gauss=sum(DE[i][i] for i in I)/e2-q
        edot=f2*(prod(ut,D['utt'])+sum(prod(t,p) for t,p in zip(Dt,D['d']))+(C+a*D['t'])*ut.real)
        medot=(dot(Et,E)+dot(Bt,mag))/e2 if dynamic else 0.
        balance=edot+sum(fn('P') for fn in der)
        net=balance+(medot+sum(fn('S') for fn in der) if dynamic else 0.)
        forces=[];em=[]
        for i in I:
            pdot=-f2*(prod(D['utt'],D['d'][i])+prod(ut,Dt[i]))
            forces.append(pdot+sum(fn('stress',i) for fn in der))
            em.append((cross(Et,mag)[i]+cross(E,Bt)[i])/e2+sum(fn('T',i) for fn in der) if dynamic else 0.)
        F=[q*x+y for x,y in zip(E,cross(J,mag))]
        return [gauss**2,(balance-dot(J,E))**2,net**2,sum((u-v)**2 for u,v in zip(forces,F)),sum((u+v)**2 for u,v in zip(forces,em)),dot(F,F),dot(J,E)**2]
    rng=random.Random(4095)
    positions=[[rng.gauss(0,1/m.sqrt(2*b)) for b in widths] for _ in range(128)]
    checks=[]
    for dyn in (False,True):
        for n in (8,16,32,64,128):
            cols=zip(*(at(x,1/n,dyn) for x in positions))
            means=[m.sqrt(sum(c)/len(positions)) for c in cols]
            checks.append(dict(dynamic=dyn,n=n,gauss_rms=means[0] if dyn else None,energy_error=means[1],energy_net=means[2],force_error=means[3],force_net=means[4],force=means[5],power=means[6]))
    def integrate(n):
        # Tensor-product Simpson in scaled coordinates with Gaussian moments.
        def f(x):
            return m.exp(-x*x)
        z=[2*(1 if i in (0,n) else 4 if i%2 else 2)*8/n/3 for i in range(n+1)]
        norm=sum(u*f(i*8/n) for i,u in enumerate(z))
        moment=sum(u*(i*8/n)**2*f(i*8/n) for i,u in enumerate(z))
        trace=(3*G**2*w*w-G**2*w*w*v*v-3*(C+a))/2+moment/norm*(3*v*v*widths[axis]-sum(widths)-.25*B**2*(1/widths[0]+1/widths[1])-9*a)/2
        return trace
    volume=m.pi**1.5/(beta*m.sqrt(a))
    return dict(r=r,axis=axis,v=v,B=B,beta=beta,w=w,Q=w*volume,
                rest_energy=(w*w+a/2)*volume,rest_pressure=volume*B**2/(2*beta),
                integrated_pressure_per_intensity=integrate(64),dPy_per_Q=-B*v*(axis==0),checks=checks)
if __name__=='__main__':
    rows=[prepare(*p) for p in ((0,0,0),(1,0,0),(1,.4,0),(-1,.4,0),(1,.4,2),(3,0,0))]
    for row in rows:
        c=row['checks']
        assert 3.99 < c[-2]['force_net']/c[-1]['force_net'] < 4.01
        assert max(c[-1][k] for k in ('gauss_rms','energy_net','force_net','force_error')) < 2e-5
        assert abs(c[4]['force_net']-c[4]['force']) < 2e-5
        if row['v']==0:
            assert abs(row['integrated_pressure_per_intensity']-row['B']**2/(2*row['beta'])) < 1e-12
        print(row['r'],row['v'],row['axis'],row['rest_pressure']/row['rest_energy'],row['integrated_pressure_per_intensity'],row['checks'][4],row['checks'][-1])
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+chr(10))
