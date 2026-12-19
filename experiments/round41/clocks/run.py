"""Clock calibration and validation on the exact invariant slab subspace."""
from pathlib import Path
import subprocess,tempfile,math,json
root=Path(__file__).resolve().parent
def slope(t,x):
    center=sum(t)/len(t)
    return sum((s-center)*v for s,v in zip(t,x))/sum((s-center)**2 for s in t)
def series(exe,m,k,T=220,A=1.,N=193):
    return [list(map(float,s.split())) for s in subprocess.check_output([exe],input=f'{m} {N} {T} {A} {k}\n',text=True).splitlines()]
def window(arr,a,b,idx=4):
    rows=[row for row in arr if a<=row[0]<=b]
    speed=slope([row[0] for row in rows],[row[2] for row in rows])
    times=[]
    for x,y in zip(rows,rows[1:]):
        if x[idx]<0<=y[idx]:times.append(x[0]-.2*x[idx]/(y[idx]-x[idx]))
    period=slope(range(len(times)),times)
    jitter=max(abs((y-x)/period-1) for x,y in zip(times,times[1:]))
    return dict(speed=speed,frequency=2*math.pi/period,cycles=len(times)-1,jitter=jitter,
                minimum_core=min(x[3] for x in rows),energy=sum(x[1] for x in rows)/len(rows))
def calibrate(exe,m,speed,A=1.):
    if not speed:return 0.
    l,r=0.,1.12
    for i in range(14):
        k=.5*(l+r)
        x=window(series(exe,m,k,100,A),20,100)
        if x['speed']<speed:l=k
        else:r=k
    return (l+r)/2

def lattice(w,v):
    u=100*math.sin(w/10)**2
    def ratio(k):
        d=u+2-2*math.cos(k)
        return math.sin(k)/math.sqrt(d*(1-.01*d))
    l,r=0.,1.15
    assert ratio(r)>abs(v)
    for i in range(55):
        k=(l+r)/2
        if ratio(k)<abs(v):l=k
        else:r=k
    return (10*math.asin(math.sqrt(u+2-2*math.cos(k))/10)-abs(v)*k)/w
def check_twist(m):
    # All 4500 vertices, exact six-edge rule on the original small graph.
    sign=lambda x,y:(-1)**(int(m>=5)*x+int(m==9)*y)
    cfg=[(x,y,z,j) for x in range(10) for y in range(10) for z in range(5) for j in range(9)]
    old={(x,y,z,j):sign(x,y)*math.sin(.3*j-.2) for x,y,z,j in cfg}
    u={(x,y,z,j):sign(x,y)*math.sin(.3*j) for x,y,z,j in cfg}
    def update(x,y,z,j,tw):
        q=u[x,y,z,j]
        L=sum(u[(x+d)%10,y,z,j]+u[x,(y+d)%10,(z+d*x*tw)%5,j]+u[x,y,z,(j+d)%9] for d in (-1,1))
        return 2*q-old[x,y,z,j]+.04*(L-7*q+(.1*q*math.log(q*q) if q else 0))
    err=0.
    for i in range(10):
        nxt={v:update(*v,1) for v in cfg}
        err=max(err,max(abs(nxt[v]-update(*v,0)) for v in cfg))
        old,u=u,nxt
    return err
def measure(data,ref):
    def obs(a,b,idx=4):
        z=window(data,a,b,idx)
        rest=window(ref,a,b,idx)
        w=z['frequency']/rest['frequency']
        lor=math.sqrt(1-z['speed']**2)
        return dict(**z,rate=w,lorentz=lor,err=w/lor-1,energy_ratio=z['energy']/rest['energy'])
    z=obs(100,220)
    z['dispersion_rate']=lattice(window(ref,100,220)['frequency'],z['speed'])
    z['coarse']=obs(100,220,5)
    z['early']=obs(20,100)
    z['late']=obs(140,220)
    return z
def main():
 with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'clock'
    subprocess.run(['c++','-std=c++17','-O3',str(root/'clock.cpp'),'-o',exe],check=True)
    records=[]
    for m in [1,5,9]:
        assert check_twist(m)==0
        ref=series(exe,m,0.)
        for speed in [0.,.10,.17,.22,.25]:
            k=calibrate(exe,m,speed)
            data=series(exe,m,k)
            z=measure(data,ref)
            row=dict(m=m,speed=speed,k=k,twist_error=0,test=z)
            if speed==.22:
                row['reverse']=measure(series(exe,m,-k),ref)
                row['wider']=measure(series(exe,m,k,N=257),series(exe,m,0,N=257))
                row['amplitude']=[dict(A=A,result=measure(series(exe,m,k,A=A),series(exe,m,0.,A=A))) for A in (.65,1.4)]
                print('checks',m,row['reverse']['rate']-z['rate'],row['wider']['rate']-z['rate'],[x['result']['err'] for x in row['amplitude']])
            records.append(row)
            print(m,speed,*['%.6g'%x for x in [z['speed'],z['rate'],z['err'],z['rate']/z['dispersion_rate']-1,z['coarse']['rate']-z['rate'],z['late']['err'],z['energy_ratio']*z['lorentz']-1,z['cycles']]])
    assert max(abs(x['test']['err']) for x in records)<.002
    assert min(x['test']['minimum_core'] for x in records)>.96
    assert max(x['test']['jitter'] for x in records)<.01
    (root/'results.json').write_text(json.dumps(records,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
