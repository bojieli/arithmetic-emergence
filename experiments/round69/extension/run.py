from pathlib import Path
from math import exp,log,cos,tau,sqrt,remainder
import json,subprocess,tempfile,statistics,cmath
root=Path(__file__).resolve().parent

# Solve in log amplitude on a reflected periodic half-cycle.
def solve(n):
    m=n//2
    q=[.5-.05*(i*.2)**2/1.01 for i in range(m+1)]
    for iteration in range(40):
        rows=[]
        for i,x in enumerate(q):
            row=[0.]*(m+2)
            row[i]=.2
            f=.2*x
            for step,w in [(1,.25),(-1,.25),(5,1),(-5,1)]:
                j=(i+step)%n
                j=min(j,n-j)
                g=w*exp(q[j]-x)
                f+=g-w
                row[j]+=g
                row[i]-=g
            row[-1]=-f
            rows.append(row)
        err=max(abs(r[-1]) for r in rows)
        if err<1e-12:break
        for i in range(m+1):
            p=max(range(i,m+1),key=lambda j:abs(rows[j][i]))
            rows[p],rows[i]=rows[i],rows[p]
            rows[i]=[v/rows[i][i] for v in rows[i]]
            for j in range(m+1):
                if i!=j and rows[j][i]:
                    rows[j]=[a-rows[j][i]*b for a,b in zip(rows[j],rows[i])]
        q=[x+r[-1] for x,r in zip(q,rows)]
    assert err<1e-12 and q[0]>.4
    g=[exp(q[min(i,n-i)]) for i in range(n)]
    norm=sum(x*x for x in g)
    bal=sum(.25*(g[(i+1)%n]-x)**2+(g[(i+5)%n]-x)**2-.2*x*x*log(x) for i,x in enumerate(g))
    out=dict(n=n,iterations=iteration,err=err,peak=g[0],tail=g[m],norm2=norm,energy_residual=bal,
             fraction5=sum(x*x for i,x in enumerate(g) if min(i,n-i)<=25)/norm)
    print(out)
    return g,out
profiles=[solve(n) for n in (100,150,300,600)]
g=profiles[1][0]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'evolve'
    subprocess.run(['c++','-std=c++17','-O3',root/'evolve.cpp','-o',exe],check=True)
    lines=subprocess.check_output([exe],text=True,input=' '.join(map(str,g))).splitlines()
rows=[list(map(float,l.split())) for l in lines]
def cross(x):return [i-x[i]/(x[i+1]-x[i]) for i in range(len(x)-1) if x[i]<0<=x[i+1]]
short=[r for r in rows if r[2]==20]
long=[r for r in rows if r[:2]==[1,2]]
def hit(r):
    a,b,t,e,u,v,x,y=r
    z=complex(x,y)
    return abs(z)>1e-12 and (3*round(5*cmath.phase(z*z)/tau))%5==a*b%5
x=cross([r[4] for r in long]); y=cross([r[5] for r in long])
assert len(x)==len(y)
evolve=dict(hits=sum(map(hit,short)),extended_hits=sum(map(hit,long)),short_error=max(r[3] for r in short),long_error=max(r[3] for r in long),
    crossings=len(x),crossing_max_time_error=.2*max(abs(a-b) for a,b in zip(x,y)))
print(evolve)
def replay():
    path=root.parents[1]/'round66'/'joint'
    base=json.loads((path/'results.json').read_text())
    data={}
    for line in (path/'samples.txt').open():
        v,u,N,m,t,a,b,o,c,x,y,tot,local,fixed,mirror=map(float,line.split())
        if m==5:continue
        data.setdefault((v,m,a,b),[]).append((u,remainder(c-o,N*.2),complex(x,y),tot,local,fixed,mirror))
    def slope(x):
        return statistics.linear_regression(range(len(x)),x).slope
    out=[]
    for k in (0,1,2,4):
        gain=statistics.mean(g)**k
        power=(sum(x*x for x in g))**k
        f=profiles[1][1]['fraction5']**k
        for v in (.25,.35,.45):
            label=dict(extra=k,speed=v,gain=gain,window_fraction=f,readings=0,clock=0,full=0,box=0,max_error_change=0)
            for z in base:
                if z['v']!=v:continue
                a,b=z['a'],z['b']
                run,blank=data[v,0,a,b],data[v,1,a,b]
                periods=[slope(cross([u[0]*gain for u in d[59:]])) for d in (run,data[0,0,a,b])]
                speed=5*slope([u[1] for u in run[59:]])
                error=periods[1]/periods[0]/sqrt(1-speed**2/1.01)-1
                label['max_error_change']=max(label['max_error_change'],abs(error-z['error']))
                clock=abs(error)<=.001
                label['clock']+=clock
                got=full=box=0
                for i,(u,shift,Z,tot,l,fix,mirror) in enumerate(run):
                    w=Z*power
                    ok=abs(w)>1e-24 and 3*round(5*cmath.phase(w)/tau)%5==a*b%5
                    got+=ok
                    if 239<=i<300:
                        guard=ok and abs(shift)>10 and l>max(2*fix,2*mirror,blank[i][4])
                        full+=guard and l>tot/2
                        box+=guard and f*l>tot/2
                label['readings']+=got
                label['full']+=clock and full==61
                label['box']+=clock and box==61
                assert got==z['correct'] and full==z['spatial'] and clock==z['clock']
            print(label)
            out.append(label)
    return out
summary=replay()
from certify import certify
proof=certify(g)
print({k:v for k,v in proof.items() if k!="q_numerators"})
(root/'results.json').write_text(json.dumps(dict(certificate=proof,profiles=[p for h,p in profiles],g=g,evolution=evolve,short=short,long=long,replay=summary),indent=2)+'\n')
