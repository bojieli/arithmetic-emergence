"""Stationary spherically symmetric logarithmic clock and Maxwell field."""
import math as m, json
from pathlib import Path
a=.1
S=4*m.pi

def solve(mode,g,R,n,scale=1):
    C=1+(m.pi*mode/6)**2
    w0=m.sqrt(C+3*a)
    Q=w0*(m.pi/a)**1.5*scale
    h=R/n
    r=[(i+.5)*h for i in range(n)]
    b=[(x*x+h*h/12)*h for x in r]
    d=[h*(i+1)**2 for i in range(n)]
    f=[m.exp(-.5*a*x*x) for x in r]
    v=[w0]*n
    # Solve -Lap f + (C - 2a ln f - v²) f = 0,
    # -Lap v + g f² v = 0, with outer radial v flux gQ/(4 pi).
    steps=m.ceil(g*C*50*scale)
    target=g
    for kstep in range(1,steps+1):
      g=target*kstep/steps
      for it in range(40):
        blocks=[]
        err1=err2=0
        for i,(x,y,z) in enumerate(zip(f,v,b)):
            l=d[i-1] if i else 0.
            k=d[i]
            p=C-2*a*m.log(x)-y*y
            s=-((x-f[i-1])*l+(x-(f[i+1] if i+1<n else 0))*k+z*x*p)
            t=-((y-v[i-1])*l+((y-v[i+1])*k if i+1<n else -g*Q/S)+g*z*x*x*y)
            err1=max(err1,abs(s/z));err2=max(err2,abs(t/z))
            A=l+k+z*(p-2*a)
            B=-2*z*x*y
            D=-g*B
            E=l+(k if i+1<n else 0)+g*z*x*x
            if i:
                aa,bb,dd,ee,j,u=blocks[-1]
                A-=l*l*aa;B-=l*l*bb;D-=l*l*dd;E-=l*l*ee
                s+=l*j;t+=l*u
            det=A*E-B*D
            blocks.append((E/det,-B/det,-D/det,A/det,(E*s-B*t)/det,(A*t-D*s)/det))
        if max(err1,err2)<1e-10:break
        dx=dy=0
        step=1
        moves=[]
        for i in reversed(range(n)):
            aa,bb,dd,ee,j,u=blocks[i]
            dx,dy=j+d[i]*(aa*dx+bb*dy),u+d[i]*(dd*dx+ee*dy)
            if dx<0 and f[i]>1e-16:step=min(step,-.7*f[i]/dx)
            moves.append((dx,dy))
        for i,(dx,dy) in enumerate(reversed(moves)):
            f[i]=max(1e-80,f[i]+step*dx);v[i]+=step*dy
      else: raise ArithmeticError((mode,g,R,n,it,err1,err2))
    w=v[-1]+g*Q/S/r[-1]
    total=K=T=P=M=field=gauss=0
    for i,(x,y,z) in enumerate(zip(f,v,b)):
        total+=S*z*x*x*y
        K+=.5*S*d[i]*(x-(f[i+1] if i+1<n else 0))**2
        T+=.5*S*z*x*x*y*y
        P+=.5*S*z*x*x*(C+a-2*a*m.log(x))
        M+=S*z*x*x*y*r[i]**2
        if i+1<n:
            gauss=max(gauss,abs(S*d[i]*(v[i+1]-y)/g-total)/Q)
            field+=.5*S*d[i]*(v[i+1]-y)**2/g
    tail=g*Q*Q/(2*S*r[-1])
    field+=tail
    energy=T+P+K+field
    return f,v,d,b,dict(mode=mode,g2=g,R=R,n=n,h=h,scale=scale,Q=Q,omega=w,central_rate=(9*v[0]-v[1])/8,
        peak=max(f),peak_radius=r[f.index(max(f))],amplitude=(9*f[0]-f[1])/8,rms=m.sqrt(M/total),energy=energy,temporal=T,potential=P,gradient=K,
        field=field,exterior=tail,matter_trace=3*T-3*P-K,virial=(3*T-3*P-K+field)/energy,
        charge_error=abs(total/Q-1),flux_error=gauss,scalar_eq=err1,electric_eq=err2,iterations=it)

def eig(state,l):
    f,v,d,b,info=state
    n=len(f)
    h=info['h']
    g=info['g2']
    c=1+(m.pi*info['mode']/6)**2
    # -M field block has exterior multipole Dirichlet-to-Neumann boundary
    # (l+1) r at last point for l>0, zero Neumann at l=0, fixed charge.
    line=[]
    for i,(x,y,z) in enumerate(zip(f,v,b)):
        left=d[i-1] if i else 0.
        right=d[i] if i+1<n else 0.
        ang=h*l*(l+1)
        base=left+right+ang
        k=base+(d[-1] if i+1==n else 0)+z*(c-2*a*m.log(x)-2*a-y*y)
        m0=base+z*g*x*x
        if l and i+1==n:m0+=(l+1)*(n-.5)*h-.5*ang
        line.append((k,-m0,2*m.sqrt(g)*x*y*z,z,left**2))
    def count(t):
        # inertia by block symmetric Schur elimination
        aa=bb=dd=0.
        cnt=-n
        for k,p,c,z,lsq in line:
            A=k-z*t-lsq*aa
            B=c+lsq*bb
            D=p-lsq*dd
            det=A*D-B*B
            cnt+=1 if det<0 else (2 if A+D<0 else 0)
            aa,bb,dd=D/det,-B/det,A/det
        return cnt
    lo,hi=-.6,1.
    assert count(lo)==0 and count(hi)>0
    for _ in range(40):
        mid=(lo+hi)/2
        if count(mid):hi=mid
        else:lo=mid
    return (lo+hi)/2
def record(g,R,h):
    n=round(R/h)
    state=solve(1,g,R,n)
    info=state[-1]
    e2=2*solve(1,g,R,n,.5)[-1]['energy']
    return dict(profile=info,split=info['energy']-e2,
                stretch_coefficient=12*(5*info['gradient']-info['field'])/15,
                curvatures=[eig(state,l) for l in range(5)])

def root(which,R,h,low,high):
    def value(g):
        n=round(R/h)
        s=solve(1,g,R,n)
        if which=='split':return 2*solve(1,g,R,n,.5)[-1]['energy']-s[-1]['energy']
        if which=='stretch':return 5*s[-1]['gradient']-s[-1]['field']
        return eig(s,which)
    assert value(low)>0>value(high)
    for i in range(16):
        mid=(low+high)/2
        if value(mid)>0:low=mid
        else:high=mid
    return [low,high]

def angular(t):
    # Integrate the azimuth analytically using the axisymmetric strain
    # diag(exp(t),exp(t),exp(-2t)), determinant one
    q=m.exp(-6*t)-1
    if q<0:J=m.asin(m.sqrt(-q))/m.sqrt(-q)
    elif q>0:J=m.asinh(m.sqrt(q))/m.sqrt(q)
    else:J=1.
    return m.exp(-t)*J,(2*m.exp(-2*t)+m.exp(4*t))/3

if __name__=='__main__':
    rows=[record(g,32,.05) for g in (.01,.03086,.05,.06,.065,.07,.08,.09,.1)]
    checks=[]
    for R,h in [(32,.2),(32,.1),(32,.05),(32,.025),(40,.05)]:
        q=record(.1,R,h)
        check=dict(R=R,h=h,standard=q)
        for key,s,lo,hi in [('quadrupole',2,.06,.07),('stretch','stretch',.07,.1),('octupole',3,.09,.1)]:
            check[key]=root(s,R,h,lo,hi)
        checks.append(check)
        print(R,h,q['curvatures'],q['stretch_coefficient'],check['quadrupole'],check['stretch'],check['octupole'])
    for row in rows:
        info=row['profile']
        row['paths']=[]
        for t in (-.05,-.01,-.001,.001,.01,.05):
            e,k=angular(t)
            row['paths'].append(dict(t=t,energy_change=(e-1)*info['field']+(k-1)*info['gradient']))
        print(info['g2'],row['split'],row['stretch_coefficient'],row['curvatures'])
    assert rows[2]['split']>0 and rows[2]['curvatures'][2]>0
    assert rows[-1]['paths'][2]['energy_change']<0 and rows[-1]['paths'][3]['energy_change']<0
    for check in checks:
        l0,l1,l2,l3,l4=check['standard']['curvatures']
        assert l0>0 and abs(l1)<3e-6 and l2<l3<0<l4
        assert .06359<check['quadrupole'][0]<.06362
    for row in rows:
        coeff=sum(x['energy_change'] for x in row['paths'][2:4])/(2e-6)
        assert abs(coeff-row['stretch_coefficient'])<.0001
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(rows=rows,checks=checks),indent=2)+'\n')
