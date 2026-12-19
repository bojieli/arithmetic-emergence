"""One-harmonic real Hessian, angular blocks and finite-radius sensitivity."""
from math import pi, sqrt, log, hypot
import json
from pathlib import Path
a=.1
def lower(B,p,m,l):
    b=(a+hypot(a,B))/2
    # Stable rationalization of the m term.
    return 4*b*p+2*a*l+(4*a*b*m*(m-1)/(2*b*m-a+hypot(a,m*B)) if m else -2*a)
def scan(r,s,A,cut):
    B=r*pi/6
    b=(a+hypot(a,B))/2
    w2=1+2*b+a+s*B*B-a*log(A*A)
    gap=min(4*w2-2*a,2*a,lower(B,0,2,0))
    neg=zero=0
    vals=[]
    err=0
    for p in range(cut//2+1):
        for m in range(cut-2*p+1):
            for l in range(cut-2*p-m+1):
                D=2*b*(2*p+m)+2*a*l
                ev=[lower(B,p,m,l),D-a+hypot(a,m*B)]
                if not p+m+l:ev[0]+=4*w2
                for v in ev:
                    mult=1 if m==0 else 2
                    if v< -1e-10:neg+=mult
                    elif abs(v)<1e-10:zero+=mult
                    else:vals.append(v)
    assert abs(min(vals)-gap)<1e-12 and zero==4 and neg==0
    return dict(r=r,s=s,A=A,beta=b,omega2=w2,cut=cut,negative=neg,zero=zero,gap=gap,
                magnetic_shift=lower(B,0,1,0),quadrupole=lower(B,0,2,0),fixed_charge_ground=4*w2-2*a)
def exact_disk(R):
    # Shift d=e-4 of regular m=1 radial ground on dimensionless disk.
    def residual(d):
        total=term=1.
        for n in range(1,300):
            term*=R*R*(n-1-d/4)/(n*(n+1))
            total+=term
            if n>R*R+4 and abs(term)<1.e-25:return total
        raise ValueError('series did not settle')
    lo=0.;hi=4.
    assert residual(lo)>0 and residual(hi)<0
    for _ in range(90):
        mid=(lo+hi)/2
        if residual(mid)>0:lo=mid
        else:hi=mid
    return (lo+hi)/2
def mesh_disk(R,N):
    # Tridiagonal half-line oscillator after y=sqrt(x)f(x). Count via LDL inertia.
    h=R/N;h2=h*h
    diagonal=[2+h2*(h2*i*i)+.75/(i*i) for i in range(1,N)]
    lo=0.;hi=8.
    for _ in range(60):
        mid=(lo+hi)/2
        b=mid*h2
        inv=0.
        for t in diagonal:
            pivot=t-b-inv
            if pivot<=0:
                hi=mid
                break
            inv=1/pivot
        else:lo=mid
    return (lo+hi)/2-4
def disks():
    rows=[]
    for R in [2,3,4,5]:
        d=exact_disk(R)
        levels=[dict(intervals=N,shift=mesh_disk(R,N)) for N in [64,128,256,512,1024,2048,4096]]
        errors=[abs(t['shift']-d) for t in levels]
        assert all(x>y for x,y in zip(errors,errors[1:])) and errors[-1]<1.e-5
        rows.append(dict(radius=R,exact_shift=d,discrete=levels))
        print(R,d,[x['shift'] for x in levels])
    return rows
def main():
    rows=[scan(r,s,A,cut) for r in (0,1,-1,2,3,5) for s in (0,1) for A in (.5,1,1.5) for cut in (2,8,24)]
    for t in rows:
        if t['s']==0 and t['A']==1 and t['cut']==8:print(t)
    d=disks()
    B=pi/6;b=(a+hypot(a,B))/2
    target=.02
    counter=dict(omega2=target,amplitude_log=(1+a+2*b-target)/(2*a),fixed_charge_ground=4*target-2*a,growth=sqrt(2*a-4*target))
    Path('results.json').write_text(json.dumps(dict(rows=rows,disks=d,counter=counter),indent=1)+'\n')
if __name__=='__main__':main()
