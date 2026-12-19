from pathlib import Path
import subprocess,math as m,cmath,tempfile,os,json
def record(n,sub,r,L,v,turns,window,kind):
    raw=subprocess.check_output([exe,*map(str,[n,sub,r,L,kind,turns,v,window])],text=True)
    rows=[list(map(float,l.split())) for l in raw.splitlines()]
    t,d,x,y,c,core,e,q=zip(*rows)
    i=next(i for i,s in enumerate(d) if abs(s)>=turns*L)-1
    def cubic(u,z):
        a,b,f,g=u[i-1:i+3]
        return b+z*((f-a)/2+z*((a+f)/2-b)+(z*z-1)*(g-3*f+3*b-a)/6)
    lo,hi=0,1
    for _ in range(50):
        z=(lo+hi)/2
        if abs(cubic(d,z))<turns*L:lo=z
        else:hi=z
    ret=cubic(t,z)
    peak=complex(cubic(x,z),cubic(y,z))
    fixed=L*turns/abs(v)
    k=min(range(len(t)),key=lambda j:abs(t[j]-fixed))
    Z=complex(x[k],y[k])
    return dict(common_time=t[k],common_phase=cmath.phase(Z),common_amplitude=abs(Z),time=ret,phase=cmath.phase(peak),amplitude=abs(peak),center_strength=min(c),minimum_core=min(core),
        energy_error=max(abs(a/e[0]-1) for a in e),charge_error=max(abs(a/q[0]-1) for a in q),
        trace=[row for j,row in enumerate(rows) if j%n==0])
import random
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'clock'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('clock.cpp'),'-o',exe],check=True)
    data={}
    for n in (4,8,16):
        for r in range(12):
            for L in (30,32,25,36,27,28):
                cfg=(n,4,r,L,.5,1,1)
                ref=record(*cfg,0) if L in (30,32) else record(n,4,r,L,-.5,1,1,2)
                raw=record(*cfg,2)
                for item in (ref,raw):del item['trace']
                data[n,r,L]=[ref,raw]
def wrap(x):return m.remainder(x,m.tau)
rows=[]
for n in (4,8,16):
  for lengths,factor in [((30,32),1),((25,),2),((36,),2),((27,28),2),((25,27,28),2)]:
    books=[[[wrap(-factor*L*(m.pi*r/12 if ideal else n*m.atan(n*m.sin(m.tau*r/(12*n*n))/2))) for L in lengths] for r in range(12)] for ideal in (True,False)]
    for kind in ('phase','common_phase'):
        rng=random.Random(61628)
        diffs=[[wrap(data[n,r,L][1][kind]-data[n,r,L][0][kind]) for L in lengths] for r in range(12)]
        err=max(abs(wrap(x-y)) for a,b in zip(diffs,books[1]) for x,y in zip(a,b))
        for sigma in (0,.05,.2):
            hits=[0,0];wrong=[[],[]]
            count=200 if sigma else 1
            for r in range(12):
                for trial in range(count):
                    z=[wrap(x+rng.gauss(0,sigma*m.sqrt(2))) for x in diffs[r]]
                    for j,book in enumerate(books):
                        pred=min(range(12),key=lambda t:sum(wrap(x-y)**2 for x,y in zip(z,book[t])))
                        hits[j]+=pred==r
                        if not sigma and pred!=r:wrong[j].append([r,pred])
            if lengths==(25,) and kind=="phase":print(n,kind,sigma,round(err,6),hits,wrong)
            rows.append(dict(L=lengths,n=n,kind=kind,sigma=sigma,err=err,hits=hits,wrong=wrong,count=count*12))
cal=[]
for lengths in [(25,),(27,28),(25,27,28)]:
    n=16
    for error in (-.01,-.005,-.001,0,.001,.005,.01):
        est=[]
        for r in range(12):
            diffs=[wrap(data[n,r,L][1]['phase']-data[n,r,L][0]['phase']) for L in lengths]
            def loss(t):
                theta=m.atan((1+error)*n*m.sin(m.tau*t/(12*n*n))/2)
                return sum(wrap(d+2*L*n*theta)**2 for L,d in zip(lengths,diffs))
            est.append(min(range(12),key=loss))
        cal.append(dict(L=lengths,error=error,est=est,hits=sum(a==b for a,b in enumerate(est))))
assert cal[-4]['hits']==12
Path('results.json').write_text(json.dumps(dict(cal=cal,runs=[dict(n=n,r=r,L=L,reference=a,raw=b) for (n,r,L),(a,b) in data.items()],rows=rows),indent=1)+'\n')
