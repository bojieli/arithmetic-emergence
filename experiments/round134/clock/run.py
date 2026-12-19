import math as m, json, tempfile, subprocess, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from statistics import mean
root=Path(__file__).parent
K=.20890894205034952
eta=1+.04*(.2*m.log(84.79318771573914)-.8)
def c(d):return (1+1/eta)/2*m.sqrt((1+eta**2)/2*(1+K-.96*K/d**2))
def fit(t,z):
    a=mean(t);b=mean(z)
    return sum((x-a)*(y-b) for x,y in zip(t,z))/sum((x-a)**2 for x in t)
def phase(v):
    z=[0.]
    for x,y in zip(v,v[1:]):z.append(z[-1]-m.remainder(y-x,m.tau))
    return z
def read(a):
    t,_,x,xp,w,p,pp,u,up,pk,N,edge,pc,uc,xc=zip(*a)
    res=dict(u_end=u[-1]/u[0],center_contrast=min(y/z for y,z in zip(u,up)),width=w[0],spread=w[-1]/w[0],
        peak=pk[-1],neutral=N[-1],edge=max(edge),separation=max(abs(y-z) for y,z in zip(x,xp)))
    for y,z,key in [(x,p,''),(xp,pp,'max_'),(xc,pc,'joint_')]:
        s=phase(z);v=fit(t,y)
        res.update({key+'v':fit(t,y),key+'rate':fit(t,s),key+'drift':s[-1]-2*s[120],
                    key+'angle':s[-1],key+'position':y[-1],key+'nonlinear':max(abs(h-t0*v) for t0,h in zip(t,y))})
    return res
def trial(d,R,S,p,gam=-1,box=144,amp=.1):
    v=subprocess.check_output([exe,*map(str,[d,box,R,S,amp,gam,*p])],text=True)
    a=[list(map(float,ln.split())) for ln in v.splitlines()]
    rows=[read([z for z in a if z[1]==n]) for n in (1,2)]
    return rows
def run(job):
    d,R,S,gam,box,amp,sign=job
    rest=trial(d,R,S,[0.,0.],gam,box,amp)
    target=.68*c(d)
    if gam<0:
        p=[.36,.42];q=[.44,.51];log=[]
        for i in range(5):
            z=trial(d,R,S,p)
            v=[a['v'] for a in z]
            log.append([p,v])
            if not i:p=q
            else:p=[x+(target-y)*(x-w)/(y-u) for x,y,w,u in zip(p,v,*log[-2])]
    else:
        p,log=pilot[(d,R,S)]
    if sign==0:p=[.30,.35];log=[]
    else:p=[x*sign for x in p]
    move=trial(d,R,S,p,gam,box,amp)
    for a,b in zip(move,rest):
        for k in ('','max_','joint_'):
            v=a[k+'v']/c(d)
            a[k+'beta']=v
            a[k+'ratio']=a[k+'rate']/b[k+'rate']
            if abs(v)<1:
                a[k+'residual']=a[k+'ratio']/m.sqrt(1-v*v)-1
                a[k+'elapsed']=a[k+'angle']/b[k+'rate']
    ts=[z['joint_elapsed'] for z in move]
    return dict(d=d,R=R,shape=S,gamma=gam,box=box,amp=amp,sign=sign,p=p,pilot=log,rest=rest,move=move,slip=ts[0]-ts[1])
def show(z):
    for i,r in enumerate(z['move']):
        print(z['d'],z['R'],z['shape'],z['gamma'],z['box'],z['amp'],i+1,*(round(r.get(k,99),7) for k in ('beta','residual','max_beta','max_residual','joint_residual','spread','u_end','drift','separation')),round(z['slip'],6))
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'wave'
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',root/'wave.cpp','-o',exe],check=True)
        with ThreadPoolExecutor(3) as pool:
            cases=[(64,0),(64,1),(12,0)]
            data=list(pool.map(run,[(d,R,S,-1,144,.1,1) for d in (4,8,16) for R,S in cases]))
            pilot={(t['d'],t['R'],t['shape']):(t['p'],t['pilot']) for t in data}
            extra=[(4,R,S,.001,144,.1,1) for R,S in cases]
            extra+=[(4,64,0,g,b,a,s) for g,b,a,s in [(0,144,.1,1),(.001,180,.1,1),(.001,144,.1,-1),(.001,144,.5,1),(.001,144,.1,0)]]
            extra+=[(8,64,0,.001,144,.1,1)]
            data+=list(pool.map(run,extra))
    for z in data:show(z)
    (root/'results.json').write_text(json.dumps(data,indent=1)+'\n')
