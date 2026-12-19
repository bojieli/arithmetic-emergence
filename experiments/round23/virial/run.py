"""Weak-inertia audit using a uniformly moving free source. Python 3.9+."""
from math import pi,sqrt,exp,fsum
from pathlib import Path
import json
alpha=.1
def grid(a,b,n):
    h=(b-a)/n
    return [(a+i*h,h*(1 if i in (0,n) else 4 if i%2 else 2)/3) for i in range(n+1)]
def data(mode,gamma):
    A=1+(pi*mode/6)**2+3.5*alpha
    b=(2*gamma-1)/4
    c=-1/12
    D=A*A+2*A*b*alpha+3*b*b*alpha**2
    R=(A*A+A*(b+c)*alpha+3*b*c*alpha**2)/D
    pref=(pi/alpha)**3/(4*pi*pi)*sqrt(pi*alpha/2)
    return A,b,D,R,pref
def action(A,b,gamma,d,v,n):
    # Simpson integration in p/sqrt(alpha) and in |cos(theta)|.
    G=1/(1-v*v)
    angles=grid(0,1,n//4)
    K=[]
    for u,w in grid(0,10,n):
        p2=alpha*u*u
        src=A+b*p2
        m=(1+gamma)*G*v*v
        avg=fsum(dw*(src+m*(A-p2*z*z/4))**2/(1+(1-d)*G*v*v*z*z) for z,dw in angles)
        K.append(w*exp(-.5*u*u)*avg)
    return fsum(K)*sqrt(2/pi/G)
def test(mode,gamma,d,n=128):
    A,b,D,R,pref=data(mode,gamma)
    expected=4*(1+gamma)*R+2*(d-1)/3
    K0=action(A,b,gamma,d,0,n)
    assert abs(K0/D-1)<1e-12
    def est(v):return 1+2*(action(A,b,gamma,d,v,n)-K0)/(D*v*v)
    observed=(4*est(.001)-est(.002))/3
    assert abs(observed-expected)<2e-8,(mode,gamma,d,observed,expected)
    return dict(mode=mode,gamma=gamma,d=d,R=R,required=1-6*(1+gamma)*R,
                Eg_per_kappa=pref*D,expected=expected,integrated=observed,
                deltaM_per_kappa=pref*D*expected,abs_err=abs(observed-expected))

def main():
    rows=[]
    for gamma in (-1,-.9,0,1/3,1):
        req=1-6*(1+gamma)*data(0,gamma)[3]
        for mode in (0,3):
            for d in sorted(set((0.,1.,2.,req))):
                row=test(mode,gamma,d)
                coarse=test(mode,gamma,d,64)
                row['mesh']=abs(row['integrated']-coarse['integrated'])
                rows.append(row)
                if d==1 or d==req and gamma==-.9:print(row)
    # Fixed snapshots of independent fully coupled calculations, n=1280.
    refs=[(0,0,.22164356210848268,2.238443095923259),(0,1,.4603590483530411,4.701399552339012),
          (3,0,1.8147440770499088,19.663890939261478),(3,1,3.6898320511443217,41.48340551435774)]
    comparisons=[]
    for mode,gamma,low,high in refs:
        pred=test(mode,gamma,1)['deltaM_per_kappa']
        for k,ref in [(.0001,low),(.001,high)]:
            comparisons.append(dict(mode=mode,gamma=gamma,kappa=k,weak=k*pred,binary=ref,relative=ref/(k*pred)-1))
    print(comparisons)
    print(max(t['abs_err'] for t in rows),max(t['mesh'] for t in rows))
    Path('results.json').write_text(json.dumps(dict(cases=rows,comparisons=comparisons),indent=2)+'\n')
if __name__=='__main__':main()
