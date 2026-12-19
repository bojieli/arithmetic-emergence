from math import exp,log,pi,sqrt
import json
from pathlib import Path
def shape(d):return pi**(d/2)*exp(d-3)
def q(w):return w*exp(4-w*w)
def e(w):return w+.5/w
peak=1/sqrt(2)
def solve(q0,s):
    a,b=(peak,10) if s else (0,peak)
    for _ in range(120):
        m=(a+b)/2
        if (q(m)>q0)==s:a=m
        else:b=m
    return .5*(a+b)
def test(d,Q,E):
    q0=Q/shape(d)
    ratio=E/Q
    if q0>=q(peak):return dict(d=d,scaled=q0,state='no minimum')
    omega=solve(q0,True);wtop=solve(q0,False)
    lower=e(omega);upper=e(wtop)
    state='too low' if ratio<lower-1e-12 else 'over barrier' if ratio>=upper else 'well'
    return dict(d=d,scaled=q0,omega=omega,wtop=wtop,threshold=lower,escape=upper,state=state)
def batch(Q,ratio):
    v=[test(d,Q,Q*ratio) for d in range(1,9)]
    return dict(Q=Q,E=Q*ratio,cases=v,admissible=[r['d'] for r in v if r['state']=='well'])
target=batch(2*shape(3),2.25)
print(target)
assert target['admissible']==[2,3]
sweep=[batch(3*shape(d),2.25) for d in range(1,9)]
assert all(r['admissible']==[d] for d,r in enumerate(sweep,1))
def force(z,d):return (2*log(abs(z))-1-d)*z
def integrate(d,speed,N,stop=12,scaled=3):
    Q=scaled*shape(d)
    omega=solve(scaled,True)
    A=exp((d+1-omega**2)/2)
    z=A+0j
    v=A*complex(speed,omega)
    E0=2.25*Q
    h=1/N
    peakQ=peakE=0
    rmin=rmax=1.
    check=[]
    for j in range(stop*N+1):
        if j%(N//8)==0:
            qq=pi**(d/2)*(z.conjugate()*v).imag
            E=pi**(d/2)*.5*(abs(v)**2+abs(z)**2*(d+2-2*log(abs(z))))
            peakQ=max(peakQ,abs(qq/Q-1))
            peakE=max(peakE,abs(E/E0-1))
            check.append([z.real/A,z.imag/A])
        rmin=min(rmin,abs(z)/A);rmax=max(rmax,abs(z)/A)
        if j==stop*N:break
        a=force(z,d)
        b=force(z+v*h/2,d)
        c=force(z+(v+a*h/2)*h/2,d)
        f=force(z+(v+b*h/2)*h,d)
        z,v=z+h*v+h*h/6*(a+b+c),v+h/6*(a+2*b+2*c+f)
    return dict(d=d,N=N,min=rmin,max=rmax,Qdrift=peakQ,Edrift=peakE,samples=check)
omega=solve(3,True)
speed=sqrt(2*omega*(2.25-e(omega)))
runs=[integrate(d,speed,n) for n in [200,400,800] for d in range(1,9)]
def difference(x,y):return max(abs(a-b) for u,v in zip(x['samples'],y['samples']) for a,b in zip(u,v))
print(runs[-1]['min'],runs[-1]['max'],max(difference(r,runs[-1]) for r in runs[-8:]),difference(runs[-9],runs[-1]),max(r['Qdrift'] for r in runs[-8:]),max(r['Edrift'] for r in runs[-8:]))
assert max(difference(r,runs[-1]) for r in runs[-8:])<1e-11
assert difference(runs[-9],runs[-1])<1e-8
print(sqrt(2),q(peak),q(.25),shape(4)/shape(3),speed,omega)
reference_runs=[]
for r in target["cases"]:
    if r["state"]!="well":continue
    kick=sqrt(max(0,2*r["omega"]*(2.25-r["threshold"])))
    for n in (400,800):
        val=integrate(r["d"],kick,n,scaled=r["scaled"])
        reference_runs.append(val)
        print(r["d"],kick,n,val["min"],val["max"],val["Edrift"])
    assert difference(*reference_runs[-2:])<1e-8
Path(__file__).with_name('results.json').write_text(json.dumps(dict(reference=target,reference_runs=reference_runs,sweep=sweep,runs=runs,scaled_speed=speed),indent=2)+'\n')
