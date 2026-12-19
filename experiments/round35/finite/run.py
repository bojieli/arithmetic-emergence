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
    return dict(mode=mode,g2=g,R=R,n=n,h=h,scale=scale,Q=Q,omega=w,central_rate=(9*v[0]-v[1])/8,
        peak=max(f),peak_radius=r[f.index(max(f))],amplitude=(9*f[0]-f[1])/8,rms=m.sqrt(M/total),energy=energy,temporal=T,potential=P,gradient=K,
        field=field,exterior=tail,matter_trace=3*T-3*P-K,virial=(3*T-3*P-K+field)/energy,
        charge_error=abs(total/Q-1),flux_error=gauss,scalar_eq=err1,electric_eq=err2,iterations=it)

if __name__=='__main__':
    seq=[solve(1,.1,R,n) for R,n in [(24,120),(24,240),(24,480),(24,960),(16,320),(32,640)]]
    controls=[solve(r,g,24,480) for r,g in [(0,.1),(-1,.1),(3,.1),(1,1e-5),(1,.01),(1,.05)]]
    controls.extend(solve(3,.1,R,20*R) for R in (40,56))
    def split(g,n):
        full,half=(solve(1,g,32,n,s) for s in (1,.5))
        return dict(full=full,half=half,gap=full['energy']-2*half['energy'])
    tests=[]
    for n in (320,640):
        weak,strong=split(.01,n),split(.1,n)
        assert weak['gap']<0<strong['gap']
        lo,hi=.01,.1
        for _ in range(15):
            mid=(lo+hi)/2
            if split(mid,n)['gap']<0:lo=mid
            else:hi=mid
        tests.append(dict(n=n,weak=weak,strong=strong,threshold=[lo,hi]))
        print(weak['gap'],strong['gap'],lo,hi)
    pairs=[]
    for eps in (.02,.01,.005):
        l,u=[solve(1,.1,24,480,1+s*eps) for s in (-1,1)]
        slope=(u['energy']-l['energy'])/(u['Q']-l['Q'])
        pairs.append(dict(eps=eps,low=l,high=u,slope=slope,error=slope-seq[2]['omega']))
    for row in seq+controls:print(*(row[k] for k in ('mode','g2','h','amplitude','omega','central_rate','energy','field','rms','virial','charge_error','flux_error')))
    print([p['error'] for p in pairs])
    assert max(abs(x['virial']) for x in seq[:4])<1e-7
    assert max(x['flux_error'] for x in seq)<1e-9
    assert abs(seq[2]['energy']-seq[-1]['energy'])<3e-6
    assert abs(controls[-2]['rms']-controls[-1]['rms'])<1e-5
    assert abs(pairs[-1]['error'])<1e-6
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(fission=tests,refinement=seq,controls=controls,first_law=pairs),indent=2)+'\n')
