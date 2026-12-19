"""Effective circular stability tests with R110 heat integration and R107 coefficients."""
import json,math,tempfile,subprocess
from pathlib import Path
P=Path(__file__).parent
lapse=json.loads((P/'lapse.json').read_text())
flux=json.loads((P/'flux.json').read_text())
rest=[row for row in lapse if row['v']==0]
def heat(n,m):
    lines=subprocess.check_output([exe,str(n),str(m)],text=True).splitlines()
    out={}
    for original,line in zip(flux[str((n,m))],lines):
        values=list(map(float,line.split()))
        table=[]
        for j,R in enumerate((160,320,640)):
            f=values[j*7:(j+1)*7]
            logs=list(map(math.log,f))
            s1=(logs[2]-logs[4])*R/2
            s5=(logs[1]-logs[5])*R/10
            s10=(logs[0]-logs[6])*R/20
            s=(4*s5-s10)/3
            row=dict(R=R,force=f[3],force_replay=f[3]/original['force'][3+j]-1,local=s,
                     near=s1,step5=s5,step10=s10,margin=3-s,radial_samples=f,
                     doubling=original['exponent'][3+j] if j<2 else None)
            table.append(row)
        out[original['label']]=table
    return out
with tempfile.TemporaryDirectory() as tmp:
    exe=tmp+'/heat'
    subprocess.run(['c++','-std=c++17','-O3',str(P/'heat.cpp'),'-o',exe],check=True)
    slopes={str((n,m)):heat(n,m) for n,m in [(6000,12),(12000,12),(24000,12),(24000,24)]}
best=slopes['(24000, 24)']
for name,a in best.items():
    print(name,*(round(b['local'],6) for b in a),'near',*[round(b['near'],6) for b in a])
def integrate(s,eps,anis,n):
    # Normalize the mean of the two force coefficients to 1. Initial radius and speed are 1.
    h=2*math.pi/n
    def f(z):
        x,y,u,v=z
        b=(x*x+y*y)**(-.5*(1+s))
        return [u,v,-(1-anis)*b*x,-(1+anis)*b*y]
    def advance(z,k,h):
        return [x+h*t for x,t in zip(z,k)]
    z=[1,0,eps,1]
    track=[1.]
    for j in range(2*n):
        a=f(z);b=f(advance(z,a,h/2));c=f(advance(z,b,h/2));d=f(advance(z,c,h))
        z=[u+h*(p+2*q+2*r+t)/6 for u,p,q,r,t in zip(z,a,b,c,d)]
        radius=math.hypot(z[0],z[1])
        track.append(radius)
        if radius<.5 or radius>2:break
    return track
def check(s,anis=0.):
    trials=[]
    for eps in (0.,.001,-.001):
        a=integrate(s,eps,anis,512);b=integrate(s,eps,anis,1024)
        error=max(abs(x-y) for x,y in zip(a,b[::2]))
        initial=error
        n=1024
        while error>=.0001 and n<16384:
            n*=2
            a,b=b,integrate(s,eps,anis,n)
            error=max(abs(x-y) for x,y in zip(a,b[::2]))
        assert error<.0001
        trials.append(dict(eps=eps,steps=len(b)-1,radial_min=min(b),radial_max=max(b),final=b[-1],step_change=error,
           initial_change=initial,resolution=n,sampled_radii=b[::n//8]))
    return dict(s=s,anis=anis,trials=trials)
deltas=[0]+[(a['long']-a['acc'])/(a['long']+a['acc']) for a in rest]
ideal={d:[check(d-1,x) for x in deltas] for d in range(2,6)}
for d,models in ideal.items():
    for row in models:
        print(d,row['anis'],*[tuple(round(z[k],7) for k in ('radial_min','radial_max','steps','step_change')) for z in row['trials']])
marginal=ideal[4][0]['trials'][1]
assert abs(marginal['final']-1-.001*4*math.pi)<1.e-8
real={k:[check(t['local']) for t in row] for k,row in best.items()}
for name,table in slopes.items():print(name,[round(x['local'],7) for x in table['4']])
action=[]
for a in rest:
    v=math.sqrt(.001*160*best['3'][0]['force']*a['long'])
    p=v*(-a['shift'])/(.001*a['long'])
    print('action',p*32,v)
    action.append(dict(r=a['r'],v=v,p=p,pR=32*p))
for k,rows in real.items():
    for w in rows:
        for tt in w['trials']:
            if tt['resolution']>1024:print('refined',k,w['s'],tt['eps'],tt['resolution'],tt['initial_change'],tt['step_change'])
out=dict(action=action,slopes=slopes,ideal=ideal,finite=real,rest=rest)
(P/'results.json').write_text(json.dumps(out,indent=1)+'\n')
