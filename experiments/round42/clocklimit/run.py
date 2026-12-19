import math
def transverse(twist):
    s=[math.sin(2*math.pi*z/5) if z in (1,2) else 0. for x in range(10) for z in range(5)]
    for step in range(20000):
        for x in range(10):
            for z in (1,2):s[5*x+5-z]=-s[5*x+z]
        def K(x,z):
            at=lambda i,j:s[5*(i%10)+j%5]
            v=at(x,z)
            return 4*v-at(x-1,z)-at(x+1,z)-at(x,z+twist*x)-at(x,z-twist*x)-(.1*v*math.log(v*v) if v else 0.)
        y=[K(x,z) for x in range(10) for z in range(5)]
        lam=sum(v*t for v,t in zip(s,y))/sum(v*v for v in s)
        err=max(abs(t-lam*v) for v,t in zip(s,y))
        if err<1e-13 and abs(max(s)-1)<1e-12:break
        s=[v-.12*t if i%5 in (1,2) else 0. for i,(v,t) in enumerate(zip(s,y))]
        s=[v/max(map(abs,s)) for v in s]
    return dict(twist=twist,step=step,M=1+lam,residual=err,profile=s)
from pathlib import Path
import subprocess,tempfile,json
root=Path(__file__).resolve().parent
def slope(t,x):
    c=sum(t)/len(t)
    return sum((j-c)*z for j,z in zip(t,x))/sum((j-c)**2 for j in t)
def diagnostics(t,d):
    rows=t[40*d:120*d+1]
    speed=slope([x[0] for x in rows],[x[2] for x in rows])
    times=[]
    for i in range(40*d,120*d):
        if t[i][4]<0<=t[i+1][4]:
            f,g,h,j=[t[l][4] for l in range(i-1,i+3)]
            def y(x):return -f*x*(x-1)*(x-2)/6+g*(x+1)*(x-1)*(x-2)/2-h*x*(x+1)*(x-2)/2+j*x*(x+1)*(x-1)/6
            l,r=0.,1.
            for _ in range(34):
                mid=(l+r)/2
                if y(mid)>0:r=mid
                else:l=mid
            times.append((i+mid)/d)
    period=slope(range(len(times)),times)
    return dict(speed=speed,omega=2*math.pi/period,jitter=max(abs((x-y)/period-1) for x,y in zip(times[1:],times)),
                E=sum(x[1] for x in rows)/len(rows),initial=t[0][1],core=min(x[3] for x in rows),cycles=len(times)-1)
def main():
    profiles=[transverse(1),dict(M=1,twist=0,profile=[0.,1.,1.,-1.,-1.]*10,residual=0)]
    models={'flat':1,'x':5,'xy':9,'odd':profiles[0]['M']}
    meshes=[(1,5),(1,10),(1,20),(2,5),(2,10),(2,20),(4,5),(4,10),(4,20),(8,20),(8,40)]
    cases=[(name,n,d,A,init) for name in models for n,d in meshes for A,init in [(1.,0)]]
    cases.extend((name,n,d,A,init) for name in models for n,d in [(1,5),(4,20)] for A,init in [(.65,0),(1.,1)])
    out=[]
    with tempfile.TemporaryDirectory() as path:
        exe=Path(path)/'clock'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'clock.cpp'),'-o',exe],check=True)
        checks=[]
        for pt in profiles:
            for tw in [1,0]:
                cfg=f"{pt['M']} 1 5 120 .22 1 2 {tw} "+' '.join(map(str,pt['profile']))+'\n'
                raw=subprocess.check_output([exe],input=cfg,text=True).splitlines()
                errs=list(map(float,raw[1::2]))
                checks.append(dict(prepared=pt['twist'],actual=tw,peak=max(errs),samples=errs[::100]))
                if pt['twist']==tw:assert max(errs)<1e-6
                else:assert max(errs)>.1
        for name,n,d,A,init in cases:
            cfg=''.join(f'{models[name]} {n} {d} 121 {v} {A} {init}\n' for v in [0,.22,.4])
            raw=iter(subprocess.check_output([exe],input=cfg,text=True).splitlines())
            rows=[]
            for v in (0.,.22,.4):
                x=diagnostics([list(map(float,next(raw).split())) for j in range(121*d+1)],d)
                if not v:rest=x
                ratio=x['omega']/rest['omega']
                lor=math.sqrt(1-x['speed']**2)
                rows.append(dict(**x,v=v,ratio=ratio,rate_error=ratio/lor-1,nominal_error=ratio/math.sqrt(1-v*v)-1,energy_error=x['E']/rest['E']*lor-1,initial_error=x['initial']/rest['initial']*math.sqrt(1-v*v)-1))
            assert next(raw,None) is None
            out.append(dict(name=name,n=n,d=d,A=A,init=init,rows=rows))
            print(name,n,d,A,init,*['%.5g'%x[k] for x in rows[1:] for k in ['speed','rate_error','energy_error','core']],flush=True)
    (root/'results.json').write_text(json.dumps(dict(models=models,profiles=profiles,cases=out,checks=checks),indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
