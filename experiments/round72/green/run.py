from math import sqrt,exp,log,pi,sin,cos,fsum,ceil,prod
from pathlib import Path
import json
root=Path(__file__).resolve().parent
def bisect(f,a,b):
    assert f(a)<0<f(b)
    for k in range(60):
        c=(a+b)/2
        if f(c)<0:a=c
        else:b=c
    return (a+b)/2
def orbit(dt):
    D=dt**-2
    r=bisect(lambda r:2+r-1/r+.2*log(r)/D,.35,.55)
    A=exp(5*(16-(1-r)*D))
    d1=r*D+15.2
    d2=(1/r-2)*D+15.2
    e=(d1+d2)/2;f=sqrt(D*D+(d1-d2)**2/4)
    p,b=e-f,e+f
    z=.5*(1+D/f)
    def trace(l):
        a,c,h,d=1,0,0,1
        for u in (A,A*r,-A*r,-A):
            j=2-(l+.8-.2*log(abs(u)))/D
            a,c,h,d=j*a-h,j*c-d,a,c
        return a+d
    return dict(dt=dt,peak=A,r=r,p=p,b=b,z=z,trace0=trace(0),trace15=trace(15),
            chi0=None if abs(p)<1e-11 else -z/p-(1-z)/b)
def tune(p):
    return orbit(bisect(lambda h:orbit(h)['p']-p,.19,.202))
o=tune(0)
orbits=[o,tune(-.01),tune(.01),orbit(.2)]
for v in orbits:print(v)
import subprocess,tempfile,hashlib
assert hashlib.sha256((root/'protocol.md').read_bytes()).hexdigest()==(root/'protocol.sha256').read_text().split()[0]
configs=[(n,.08,0,(1,1,1)) for n in [40,100,200,400,800,1600,3200]]+[(1600,.04,0,(1,1,1)),(3200,.08,0,(.5,1,1.5)),(3200,.08,1,(1,1,1)),(40,.08,1,(1,1,1))]
stdin=''
for n,h,i,w in configs:
    v=orbits[i]
    stdin+=' '.join(map(str,(n,h,0 if i==0 else v['p'],v['b'],v['z'],*w)))+'\n'
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'green'
    subprocess.run(['c++','-O3','-std=c++17',root/'heat.cpp','-o',exe],check=True)
    blocks=subprocess.check_output([exe],input=stdin,text=True).strip().split('end')
rows=[]
def stats(sample,config):
    n,h,i,w=config;v=orbits[i]
    p=0 if i==0 else v['p']
    values={}
    for line in sample.splitlines():
        if not line:continue
        x,y,z,g=line.split()
        values[int(x),int(y),int(z)]=float(g)
    probes=[]
    for r in [2,3,4,6,8,12,16,24,32,48,64,96]:
        for direction in [(1,0,0),(0,1,0),(0,0,1),(.6,.8,0),(1/3,2/3,2/3)]:
            key=tuple(round(5*r*x) for x in direction)
            if key not in values or sum(a*a for a in key)!=25*r*r:continue
            def shift(j,d):
                return values[tuple(x+d*(t==j) for t,x in enumerate(key))]
            slope=sum((shift(j,-1)-shift(j,1))/.4*x for j,x in enumerate(direction) if x)
            c=v['z']/(4*pi*1.01)
            q=sqrt(sum(x*x/a for x,a in zip(direction,w)))
            anis=1/(sqrt(prod(w))*q)
            mass=sqrt(-p/1.01)*r*q
            G=values[key]
            probes.append(dict(r=r,key=key,G=G,gradient=slope,potential_ratio=r*G/c,force_ratio=slope*r*r/c,
                predicted_potential=anis*exp(-mass),predicted_force=anis*exp(-mass)*(1+mass)))
    return dict(n=n,h=h,p=p,w=w,origin=values[0,0,0],test=values[1,2,3],axis1=values[5,0,0],probes=probes)
for block,cfg in zip(blocks,configs):
    result=stats(block,cfg);rows.append(result)
    print(cfg,[(j['r'],round(j['potential_ratio'],5),round(j['force_ratio'],5)) for j in result['probes'] if not j['key'][1] and not j['key'][2]])
def direct(n,v,project):
    # Independent folded momentum sum with explicit 2x2 matrix inversion.
    D=v['dt']**-2;A=v['peak']
    x=D-.8+.2*log(A);y=D-.8+.2*log(A*v['r'])
    def e(i):
        return 2*(1-cos(10*pi*i/n))+.5*(1-cos(2*pi*i/n))
    pts=[(0,0,0),(1,2,3),(5,0,0),(10,0,0),(9,0,0),(11,0,0)]
    h=range(n//2+1)
    E=list(map(e,h))
    values=[[cos(2*pi*j*k/n)*(1 if j in (0,n//2) else 2) for j in h] for k in range(12)]
    radial=[]
    poles=0;smallest=1e10
    for i in h:
        for j in h:
            for k in h:
                if project and i==j==k==0:continue
                l=E[i]+E[j]+E[k]
                if l<v['p']:poles+=prod(1 if z in (0,n//2) else 2 for z in (i,j,k))
                smallest=min(smallest,abs(l-v['p']))
                s=(l-(x+y)/2-D)/((l-x)*(l-y)-D*D)
                radial.append((s,i,j,k))
    vec=[fsum(s*values[a][i]*values[b][j]*values[c][k] for s,i,j,k in radial)*125/n**3 for a,b,c in pts]
    return dict(n=n,p=v['p'],project=project,below_pole=poles,nearest=smallest,origin=vec[0],test=vec[1],axis1=vec[2],axis2=vec[3],gradient2=(vec[4]-vec[5])/.4)
checks=[]
for j,i in [(0,0),(1,-1)]:
    r=rows[i];d=direct(40,orbits[j],not j);a=r['probes'][0]
    errs=[abs(r[k]-d[k]) for k in ('origin','test','axis1')]+[abs(d['axis2']-a['G']),abs(d['gradient2']-a['gradient'])]
    print("errs",errs)
    assert max(errs)<1e-10
    checks.append(dict(direct=d,max_error=max(errs)))
periodic=[direct(40,orbits[1],True)]
for v in orbits[2:]:
    for n in (40,80,120):
        periodic.append(direct(n,v,False))
convergence=max(abs(a['force_ratio']-b['force_ratio']) for a,b in zip(rows[5]['probes'],rows[7]['probes']))
for i in (6,8,9):
    print(i,[(p['key'],round(p['force_ratio'],6),round(p['predicted_force'],6)) for p in rows[i]['probes'] if p['r'] in (12,24,48)])
print(checks,convergence,periodic)
def forced(v,l,cycles):
    past=x=0.;out=[];a=v['peak'];dt=v['dt']
    for j in range(cycles):
        avg=0.
        for u in [a,a*v['r'],-a*v['r'],-a]:
            avg+=x/4
            past,x=x,2*x-past+dt*dt*(1-(l+.8-.2*log(abs(u)))*x)
        if j+1 in (8,16,32,64,128,256,512,1024,2048):out.append([j+1,avg])
    return out
r=o['r']
x=4*sin(pi*5/3200)**2+sin(pi/3200)**2
dynamics=dict(zero=forced(o,0,128),first=forced(o,x,2048),lambda_first=x,
              first_chi=o['z']/x+(1-o['z'])/(x-o['b']),baseline=forced(orbits[-1],0,32))
ratio=rows[6]['probes']
target=max(abs(r['force_ratio']-1) for r in ratio if r['r'] in (12,24,48))
box=[(a['n'],p['force_ratio']) for a in rows[:7] for p in a['probes'] if p['r']*100==3*a['n'] and p['key'][0]==5*p['r']]
diff=checks[1]['direct']['axis2']-periodic[0]['axis2']
assert abs(diff-orbits[1]['chi0']/8**3)<1e-11
print(dynamics,target,box)
data=dict(orbits=orbits,runs=rows,checks=checks,periodic=periodic,quad_error=convergence,dynamics=dynamics,
          max_target_error=target,fixed_fraction=box,zero_mode_shift=diff)
(root/'results.json').write_text(json.dumps(data,indent=1)+'\n')
