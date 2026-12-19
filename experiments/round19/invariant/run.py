"""Recover a reduced Hamiltonian from noisy single-site traces. Python 3.10+ stdlib."""
import cmath,json,math,random,statistics
from pathlib import Path
SEED=190042
DT=.05
N=240
TRUE=(1.3,(math.pi/6)**2,.1)
# A, radial velocity/A, tangential velocity/A, phase
training=[(r,*x) for r in (0,1) for x in ((.65,.35,.85,.3),(.95,-.15,1.45,-.7),(1.35,.2,1.15,.5))]
held=[(r,*x) for r in (2,3) for x in ((.39,-.21,1.25,.8),(1.13,.25,2.2,.15),(1.95,.12,1.8,-.6))]
flat=[(r,1.,0.,math.sqrt(TRUE[0]+r*r*TRUE[1]),.1) for r in (0,1)]
def initial(cfg):
    r,A,d,w,t=cfg
    x=A*cmath.exp(1j*t)
    return x,x*complex(d,w)
def energy(x,v,r,b,model='log'):
    c,k,a=b;s=abs(x)**2
    return (abs(v)**2+(c+k*r*r)*s-(a*s*(math.log(s)-1) if model=='log' else a*s*s/2))/2
def evolve(cfg,b=TRUE,sub=8,model='log'):
    r=cfg[0]; x,v=initial(cfg);dt=DT/sub
    def F(x):return -(b[0]+b[1]*r*r-b[2]*(math.log(abs(x)**2) if model=='log' else abs(x)**2))*x
    positions=[x];speeds=[v]
    for n in range(N*sub):
        p=F(x);q=F(x+v*(dt/2));u=F(x+(v+p*dt/2)*(dt/2));z=F(x+(v+q*dt/2)*dt)
        x+=dt*(v+(p+q+u)*dt/6)
        v+=dt*(p+2*q+2*u+z)/6
        if (n+1)%sub==0:positions.append(x);speeds.append(v)
    return positions,speeds
records={t:evolve(t) for t in training+held+flat}
def noisify(cfgs,sigma,rng):
    return [(cfg[0],[x+sigma*complex(rng.gauss(0,1),rng.gauss(0,1)) for x in records[cfg][0]]) for cfg in cfgs]
# phi=sin^4(pi t/T), double integration by parts
J=48
w=[math.sin(math.pi*i/J)**4 for i in range(J+1)]
dd=[2*(math.pi/(J*DT))**2*(math.cos(2*math.pi*i/J)-math.cos(4*math.pi*i/J)) for i in range(J+1)]
# composite Simpson rule
for j in range(1,J):
    weight=4 if j%2 else 2
    w[j]*=weight;dd[j]*=weight
def design(traces,model):
    rows=[]
    for r,X in traces:
        Y=[-x*(math.log(abs(x)**2) if model=='log' else abs(x)**2) for x in X]
        for start in range(0,N-J+1,12):
            x=X[start:start+J+1];y=Y[start:start+J+1]
            a=sum(map(complex.__mul__,x,w))
            b=sum(map(complex.__mul__,y,w))
            c=-sum(map(complex.__mul__,x,dd))
            rows.extend([(a.real,r*r*a.real,b.real,c.real),(a.imag,r*r*a.imag,b.imag,c.imag)])
    return rows
def fit(traces,model='log',m=3):
    rows=design(traces,model)
    mat=[[math.fsum(t[i]*t[j] for t in rows) for j in list(range(m))+[3]] for i in range(m)]
    norm=max(abs(row[i]) for i,row in enumerate(mat))
    for i in range(m):
        j=max(range(i,m),key=lambda j:abs(mat[j][i]))
        mat[i],mat[j]=mat[j],mat[i]
        d=mat[i][i]
        if abs(d)<norm*1e-13:return None
        mat[i]=[x/d for x in mat[i]]
        for j in range(m):
            if i!=j:mat[j]=[x-mat[j][i]*y for x,y in zip(mat[j],mat[i])]
    return tuple(t[-1] for t in mat)+(0.,)*(3-m)
def stats(a):
    q=sorted(a);n=len(q)
    return dict(mean=statistics.fmean(q),sd=statistics.pstdev(q),median=statistics.median(q),p95=q[math.ceil(.95*n)-1],maximum=max(q))
def rms(a):return math.sqrt(statistics.fmean(x*x for x in a))
def exactE(cfg):return energy(*initial(cfg),cfg[0],TRUE)
# Estimate center position and velocity from noisy local readings by quartic least squares
# over a one-time-unit window at t=6. Even and odd powers decouple.
t=[j*DT for j in range(-10,11)]
def weights(degrees,i):
    mat=[[sum(x**(a+b) for x in t) for b in degrees]+[float(a==i)] for a in degrees]
    for j in range(len(mat)):
        mat[j]=[x/mat[j][j] for x in mat[j]]
        for l in range(len(mat)):
            if j!=l:mat[l]=[x-mat[l][j]*y for x,y in zip(mat[l],mat[j])]
    return [sum(z[-1]*x**d for z,d in zip(mat,degrees)) for x in t]
wx,wv=weights((0,2,4),0),weights((1,3),1)
def observed_energy(x,r,b):
    a=x[110:131]
    return energy(sum(map(complex.__mul__,a,wx)),sum(map(complex.__mul__,a,wv)),r,b)
def err(b,model='log'):
    return rms([energy(*initial(cfg),cfg[0],b,model)/exactE(cfg)-1 for cfg in held])
def prediction(b,model):
    dev=[]
    for cfg in held:
        y=evolve(cfg,b,4,model)[0];x=records[cfg][0]
        dev.append(rms([abs(p-q) for p,q in zip(x,y)])/rms([abs(p) for p in x]))
    return dev
out=dict(seed=SEED,dt=DT,training=training,held=held,truth=TRUE,experiments=[])
drift=max(abs(energy(x,v,cfg[0],TRUE)/exactE(cfg)-1) for cfg in records for x,v in zip(*records[cfg]))
check=max(abs(x-y) for cfg in records for x,y in zip(records[cfg][0],evolve(cfg,sub=16)[0]))
out.update(drift=drift,step_difference=check)
print('integration',drift,check)
noiseless=noisify(training,0,random.Random(1))
out['controls']={}
for model,m in [('log',3),('cubic',3),('linear',2)]:
    b=fit(noiseless,model,m)
    out['controls'][model]=dict(coefficients=b,energy_rms=err(b,model),trajectory_relative_rms=prediction(b,model))
print(out['controls'])
# Exact structural controls using unit circular trajectories
unit=[(r,[cmath.exp(1j*(i*DT*w0+phase)) for i in range(N+1)]) for r,A,d,w0,phase in flat]
assert fit(unit)==None and fit(noiseless[:3])==None
for sigma in (0,.001,.01,.03):
    rng=random.Random(SEED)
    coeff=[];errors=[];noisy_errors=[];raw_errors=[];cubic=[];linear=[]
    for i in range(1 if sigma==0 else 100):
        data=noisify(training,sigma,rng);b=fit(data)
        traces=noisify(held,sigma,rng)
        coeff.append(b)
        errors.append(err(b))
        raw_errors.append(rms([observed_energy(a,r,b)/exactE(cfg)-1 for cfg,(r,a) in zip(held,traces)]))
        noisy_errors.append(rms([observed_energy(a,r,b)/exactE(cfg)*(TRUE[2]/b[2])**1.5-1 for cfg,(r,a) in zip(held,traces)]))
        cubic.append(err(fit(data,'cubic'),'cubic'))
        linear.append(err(fit(data,'linear',2),'linear'))
    row=dict(sigma=sigma,repeats=len(coeff),params=[stats(c) for c in zip(*coeff)],energy_given_launch=stats(errors),
             energy_local=stats(raw_errors),energy_spatial=stats(noisy_errors),cubic_given_launch=stats(cubic),linear_given_launch=stats(linear))
    print(sigma,[round(x['mean'],7) for x in row['params']],[(k,round(row[k]['median'],6),round(row[k]['p95'],6)) for k in ('energy_given_launch','energy_local','energy_spatial','cubic_given_launch','linear_given_launch')])
    out['experiments'].append(row)
# Reintegrate the original field energy on a radial grid to test the spatial normalization.
def radial(cfg,cbase,n):
    r=cfg[0];x,v=initial(cfg);alpha=TRUE[2];k=(math.tau*r/12)**2
    beta=alpha/cbase**2
    h=9/math.sqrt(beta)/n
    total=[]
    for i in range(n):
        R=(i+.5)*h
        g=math.exp(-beta*R*R/2);mag=abs(x*g)**2
        density=(abs(v*g)**2+(cbase**2*(beta*R)**2+k+1+alpha-alpha*math.log(mag))*mag)/2
        total.append(4*math.pi*R*R*h*density)
    return math.fsum(total)
out['normalization']=[]
for speed in (.5,1,2):
    factor=(math.pi*speed**2/TRUE[2])**1.5
    d=3
    ratio=math.exp(-TRUE[2]*d*d/(2*speed**2))
    recovered=math.sqrt(-TRUE[2]*d*d/(2*math.log(ratio)))
    emax=max(abs(radial(cfg,speed,n)/(factor*exactE(cfg))-1) for n in (256,512) for cfg in held)
    assert abs(speed-recovered)<1e-12 and emax<1e-12
    out['normalization'].append(dict(speed=speed,integral_check=emax,energy_vs_unit_speed=speed**3,second_detector_ratio=ratio,recovered_speed=recovered))
assert drift<1e-8 and check<1e-7
assert out['experiments'][2]['energy_given_launch']['p95']<.002
assert out['experiments'][2]['energy_spatial']['p95']<.04
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
