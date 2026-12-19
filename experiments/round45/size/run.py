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
out=[]
with tempfile.TemporaryDirectory() as d:
    exe=d+'/clock'
    subprocess.run(['c++','-std=c++17','-O3','clock.cpp','-o',exe],check=True)
    for name,M in [('uniform',1),('odd',transverse(1)['M'])]:
        for L in [9,19,39,77,153,305,609]:
            for n in [1,2,4]:
                div=5*n
                cfg=''.join(f'{M} {n} {div} 121 {v} 1 0 {L}\n' for v in [0,.4])
                raw=iter(subprocess.check_output([exe],input=cfg,text=True).splitlines())
                runs=[]
                for v in (0,.4):
                    t=[list(map(float,next(raw).split())) for j in range(121*div+1)]
                    z=diagnostics(t,div)
                    z['concentration']=min(row[5] for row in t)
                    runs.append(z)
                rest,move=runs
                rate=move['omega']/rest['omega']
                err=rate/math.sqrt(1-move['speed']**2)-1
                print(name,L,n,*[round(x,7) for x in [move['speed'],move['concentration'],move['jitter'],err]],flush=True)
                out.append(dict(mode=name,L=L,n=n,rate=rate,relative_error=err,runs=runs))
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
