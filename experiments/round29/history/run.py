"""Clock phase histories on two prescribed backgrounds. Standard Python 3."""
import cmath,math,json,random
from pathlib import Path

intervals=((-0.5,.5),(1.25,2.75))
def scale(t):
    return 1+t*t/3
def duration(t):
    return t+t**3/9
proper=[duration(y)-duration(x) for x,y in intervals]
ratio=proper[1]/proper[0]
q=ratio/1.5
rng=random.Random(290714)
def evolve(model,bg,m,n):
    def frequency(t):
        if model=='light' or bg=='flat':
            return m
        if bg=='compensated':
            return (m/scale(t))*scale(t)
        return m*scale(t)
    def acceleration(t,u):
        alpha=.1/1.3 if model=='log' else 0.
        return -frequency(t)**2*(1-alpha*math.log(abs(u)**2))*u
    h=1/n
    u=1+0j
    v=1j*frequency(-.5)
    trace=[u]
    for i in range(int(n*3.25)):
        t=i/n-.5
        a=acceleration(t,u)
        b=acceleration(t+h/2,u+h*v/2)
        c=acceleration(t+h/2,u+h*(v+h*a/2)/2)
        d=acceleration(t+h,u+h*(v+h*b/2))
        u+=h*(6*v+h*(a+b+c))/6
        v+=h*(a+2*b+2*c+d)/6
        if (i+1)%(n//64)==0:
            trace.append(u)
    return trace
def phases(trace,step=1,sd=0.):
    result=[]
    for x,y in intervals:
        r=trace[round((x+.5)*64):round((y+.5)*64)+1:step]
        p=[cmath.phase(z)+rng.gauss(0,sd) for z in r]
        result.append(sum(math.remainder(b-a,math.tau) for a,b in zip(p,p[1:])))
    return result
def summarize(trace,m):
    p=phases(trace)
    return dict(ratio=p[1]/p[0],phase=p,flat_calibrated_times=[x/m for x in p],
        min_amplitude=min(map(abs,trace)),max_amplitude=max(map(abs,trace)))
rows=[]
for model in ['light','massive','log']:
    for m in ([math.sqrt(1.3),4,16] if model!='light' else [4]):
        traces={bg:evolve(model,bg,m,1024) for bg in ('flat','curved','compensated')}
        drift=max(abs(a-b) for a,b in zip(traces['flat'],traces['compensated']))
        assert drift<1e-10
        if model=='light':assert traces['flat']==traces['curved']
        err=max(abs(a-b) for a,b in zip(traces['curved'],evolve(model,'curved',m,512)))
        assert err<.0001
        res={k:summarize(v,m) for k,v in traces.items()}
        print(model,m,res['curved'],err)
        rows.append(dict(model=model,m=m,histories=res,max_flat_compensated=drift,
                         max_step_change=err))
        if model=='log' and m==math.sqrt(1.3):
            rotor=traces
checks=[]
for step in (1,16,32):
    for sd in (.02,.1):
        for name,z in rotor.items():
            correct=0
            for _ in range(1000):
                p=phases(z,step,sd)
                high=(p[1]-(1.5+ratio)/2*p[0])>0
                correct+=high==(name!='flat')
            checks.append(dict(background=name,step=step/64,sd=sd,
                 trials=1000,correct=correct))
            print(name,step,sd,correct)
def reconstruct(trace,amp_noise,stride):
    # Sample the reference light phase at fixed increments. Overall scale cancels.
    h=4*stride/64
    u=[z+amp_noise*complex(rng.gauss(0,1),rng.gauss(0,1)) for z in trace][::stride]
    vals=[]
    for i in range(len(u)):
        if i==0: curv=2*u[0]-5*u[1]+4*u[2]-u[3]
        elif i==len(u)-1: curv=2*u[-1]-5*u[-2]+4*u[-3]-u[-4]
        else: curv=u[i+1]+u[i-1]-2*u[i]
        w2=-(curv/u[i]).real/(h*h*(1-.1/1.3*math.log(abs(u[i])**2)))
        if w2<=0:return None
        vals.append(math.sqrt(w2))
    integrals=[]
    for x,y in intervals:
        v=vals[round((x+.5)*64/stride):round((y+.5)*64/stride)+1]
        integrals.append(sum(v)-.5*(v[0]+v[-1]))
    return integrals[1]/integrals[0]
inverse=[]
for bg,z in rotor.items():
    for stride,sd in ((1,0),(1,1e-5),(1,1e-4),(4,0),(4,1e-4),(8,1e-4)):
        ratios=[reconstruct(z,sd,stride) for _ in range(200 if sd else 1)]
        valid=[x for x in ratios if x is not None]
        inverse.append(dict(stride=stride,background=bg,sd=sd,accepted=len(valid),total=len(ratios),
                       ratio=sum(valid)/len(valid) if valid else None,
                       rmse=math.sqrt(sum((x-(ratio if bg!="flat" else 1.5))**2 for x in valid)/len(valid)) if valid else None))
print(inverse)
worldline={}
for bg in ['flat','curved','compensated']:
    delta=proper if bg=='curved' else [1.,1.5]
    worldline[bg]=dict(phase=[math.sqrt(1.3)*x for x in delta],ratio=delta[1]/delta[0])
out=dict(inverse=inverse,proper=proper,proper_ratio=ratio,results=rows,worldline=worldline,
     bounded_drift_threshold=(math.sqrt(q)-1)/(math.sqrt(q)+1),
     noisy=checks)
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
