"""Single-site exact continuum crossing and noisy blind inversion. Python 3 only."""
import math,cmath,json,random
from pathlib import Path
rng=random.Random(310723)
D=(math.pi/6)**2
alpha=.1
H=math.exp(D/(2*alpha))
N=500
T=[(i-40)/4 for i in range(81)]
def omega(r,A):
    return math.sqrt(1.3+D*r*r-2*alpha*math.log(A))
def gam(v):
    return (1-v*v)**-.5
def wave(p,impact=0):
    r,v,A,G,s,t0,phase=p
    u=omega(r,A)
    return [G*A*cmath.exp(-.5*alpha*((gam(v)*v*s*(t-t0))**2+impact**2)+1j*(phase+gam(v)*u*s*(t-t0))) for t in T]
def worlds():
    A=math.exp(rng.uniform(-.45,.45))
    G=math.exp(rng.uniform(-.4,.4))
    v=rng.uniform(.33,.59)
    s=rng.uniform(.88,1.12)
    t0=rng.uniform(-1,1)
    phi=rng.random()*math.tau
    w=v*omega(1,A)/omega(0,A)
    h=s*gam(v)*v/(gam(w)*w)
    return [(0,v,A,G,s,t0,phi),(1,v,A*H,G/H,s,t0,phi),(1,w,A,G,h,t0,phi)]
def fit(y):
    # Fixed grid. Fit a quadratic to log amplitude, a line to unwrapped phase.
    amp=list(map(abs,y))
    p=[cmath.phase(y[0])]
    for l,r in zip(y,y[1:]):
        p.append(p[-1]+cmath.phase(r*l.conjugate()))
    a,b,c,d,e=[sum(t**i for t in T) for i in range(5)]
    assert b==d==0
    logs=list(map(math.log,amp))
    av=sum(logs)/a
    linear=sum(t*x for t,x in zip(T,logs))/c
    q=(sum(t*t*x for t,x in zip(T,logs))-av*c)/(e-c*c/a)
    if q>=0:return None
    peak=av-q*c/a-linear**2/(4*q)
    phase=sum(t*x for t,x in zip(T,p))/c
    return -2*q,phase,peak
def infer(f,s,G):
    if not f:return None
    width,freq,lnpeak=f
    gamma=math.sqrt(1+width/(alpha*s*s))
    v=math.sqrt(1-gamma**-2)
    r2=((freq/(gamma*s))**2-1.3+2*alpha*(lnpeak-math.log(G)))/D
    return v,1/gamma,s/gamma,int(r2>.5)
def rmse(z):
    return math.sqrt(sum(x*x for x in z)/len(z))
cases=[worlds() for _ in range(N)]
maxerr=max(max(abs(x-y) for x,y in zip(wave(row[0]),wave(p))) for row in cases for p in row[1:])
assert maxerr<1e-12
for row in cases:
    for p in row:
        v,rate,slope,r=infer(fit(wave(p)),p[4],p[3])
        assert abs(v-p[1])<1e-10 and r==p[0]
rows=[]
for sigma,sc,sg in ((.003,0,0),(.02,0,0),(.02,.02,.1),(.02,.05,.3),(.02,.1,.6)):
    observed=[]
    for i,row in enumerate(cases):
        for j,p in enumerate(row):
            y=[x+sigma*complex(rng.gauss(0,1),rng.gauss(0,1)) for x in wave(p)]
            s=p[4]*math.exp(sc*rng.gauss(0,1))
            G=p[3]*math.exp(sg*rng.gauss(0,1))
            observed.append(((y,s,G),i,j))
    rng.shuffle(observed)
    predictions=[]
    for (y,s,G),_,_ in observed:
        f=fit(y)
        predictions.append((infer(f,s,G),infer(f,s,1),infer(f,1,1)))
    stats=[]
    for k in range(3):
        v=[];rate=[];slope=[];correct=[0]*3
        for pred,(_,i,j) in zip(predictions,observed):
            p=cases[i][j]
            z=pred[k]
            if z is None:continue
            v.append(z[0]-p[1])
            rate.append(z[1]-1/gam(p[1]))
            slope.append(z[2]-p[4]/gam(p[1]))
            correct[j]+=int(z[3]==p[0])
        stats.append(dict(invalid=3*N-len(v),speed_rmse=rmse(v),rate_rmse=rmse(rate),
                          time_per_tick_rmse=rmse(slope),correct=correct))
    rows.append(dict(signal_noise=sigma,log_tick_noise=sc,log_gain_noise=sg,stats=stats))
    print(sigma,sc,sg,[(round(s['speed_rmse'],5),round(s['rate_rmse'],5),round(s['time_per_tick_rmse'],5),s['correct'],s['invalid']) for s in stats])
p=cases[0]
for z in p:print(z,z[4]/gam(z[1]))
impact=math.sqrt(D)/alpha
impact_error=0.
for p,q,_ in cases:
    q=list(q)
    q[3]=p[3]
    impact_error=max(impact_error,max(abs(x-y) for x,y in zip(wave(p),wave(q,impact))))
assert impact_error<1e-12
fixed=[]
for r in (0,1):
    for pp,_,_ in cases:
        p=list(pp)
        p[0]=r
        p[2]=1.
        y=[x+.02*complex(rng.gauss(0,1),rng.gauss(0,1)) for x in wave(p)]
        fixed.append((y,p[4],r))
rng.shuffle(fixed)
fixed_correct=0
for y,s,r in fixed:
    b,f,peak=fit(y)
    gamma2=1+b/(alpha*s*s)
    fixed_correct+=int((f*f/(gamma2*s*s)-1.3>D/2)==r)
print(fixed_correct,impact_error)
out=dict(unit_amplitude_trials=len(fixed),unit_amplitude_correct=fixed_correct,
         impact=impact,impact_error=impact_error,samples_per_world=N,gain_ratio=H,alias_error=maxerr,
         world_example=p,columns=['both','time_only_assume_unit_gain','neither_assume_units'],rows=rows)
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
