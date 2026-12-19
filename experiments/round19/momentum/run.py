"""Charge and approximate momentum of the semidiscrete log wave."""
import math as m, cmath, json
from pathlib import Path
if not __debug__: raise RuntimeError("Enable assertions")
a=.1; C=1+3*a
def avg(v):return m.fsum(v)/len(v)
def lam(n):return (2*m.sin(m.pi/n)*n/12)**2
def mode(n):return [cmath.exp(1j*m.tau*i/n) for i in range(n)]
def charge_trial(n,e):
    w=m.sqrt(C+lam(n))
    z=[(v+e)/m.sqrt(1+e*e) for v in mode(n)]
    Q=avg([w*abs(v)**2 for v in z])
    k=avg([abs((v-z[j-1])*n/12)**2 for j,v in enumerate(z)])
    ent=avg([abs(v)**2*m.log(abs(v)**2) for v in z])
    delta=.5*(k-lam(n)-a*ent)
    assert abs(Q-w)<1e-13 and delta<0
    return dict(e=e,delta=delta,charge_error=abs(Q-w),entropy=ent)
def torque(z,h):
    # Stable evaluation for real or complex fields, ignoring zero edges.
    return a*.5/h*avg([(v.conjugate()*z[j-1]).real*2*m.log(abs(z[j-1])/abs(v)) if v and z[j-1] else 0. for j,v in enumerate(z)])
def acceleration(z,h):
    return [(z[i-1]+z[(i+1)%len(z)]-2*v)/h**2+(a*2*m.log(abs(v))-C)*v if v else (z[i-1]+z[(i+1)%len(z)])/h**2 for i,v in enumerate(z)]
def momentum(z,p,h):
    return avg([(v.conjugate()*(z[(j+1)%len(z)]-z[j-1])).real for j,v in enumerate(p)])/(2*h)
def gradient(z,h):
    return avg([abs((v-z[j-1])/h)**2 for j,v in enumerate(z)])
def init(n,kind):
    if kind=='smooth':
        z=[(1+.22*u.real+.11*(u*u).imag)*u for u in mode(n)]
    elif kind=='tile':
        z=[(1.,1.25,.75,1.)[i%4] for i in range(n)]
    elif kind=='defect':
        z=[1.]*n
        h=12/n
        for j in range(n//4+1):z[j]=z[-j]=min(1.,max(0.,(j-2)*h))
        z[0]=m.sqrt(h);z[1]=2*m.sqrt(h);z[-1]=0.
    else:z=mode(n)
    return z
def evolve(n,steps):
    h=12/n
    z=init(n,'smooth')
    p=[1j*m.sqrt(C+lam(n))*v for v in z]
    def charge():return avg([(u.conjugate()*v).imag for u,v in zip(z,p)])
    P0=momentum(z,p,h);Q0=charge();dt=2/(steps*n)
    force=acceleration(z,h)
    peak=0
    for j in range(steps*n):
        p=[u+dt*.5*v for u,v in zip(p,force)]
        z=[u+dt*v for u,v in zip(z,p)]
        force=acceleration(z,h)
        p=[u+dt*.5*v for u,v in zip(p,force)]
        peak=max(peak,abs(momentum(z,p,h)-P0))
    return dict(P0=P0,drift=momentum(z,p,h)-P0,peak=peak,charge_error=abs(charge()-Q0))
def main():
    output=[]
    for n in (48,96,192,384,768):
        h=12/n
        row=dict(n=n,ds=h,trials=[charge_trial(n,e) for e in (.01,.1,.5)])
        for kind in ['smooth','defect','tile','pure']:
            z=init(n,kind)
            t=torque(z,h)
            rhs=momentum(z,acceleration(z,h),h)
            grad=gradient(z,h)
            assert abs(t-rhs)<1e-9 and abs(t)<=a*h*grad+1e-14
            row[kind]=dict(torque=t,gradient=grad,derivative_check=abs(t-rhs))
        assert abs(row['defect']['torque']+a*h*m.log(4)/12)<1e-12
        if n<=384:
            row['coarse']=evolve(n,2)
            row['fine']=evolve(n,4)
            assert row['fine']['charge_error']<1e-12
        output.append(row)
        print(n,[round(row[k]['torque'],10) for k in ('smooth','defect','tile')],row['defect']['gradient'],row.get('fine'),row.get('coarse'))
    Path('results.json').write_text(json.dumps(output,indent=2)+'\n')
if __name__=='__main__':main()
