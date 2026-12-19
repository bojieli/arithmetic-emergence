"""Finite cylinder energy, independent local quadrature and flux integration."""
from pathlib import Path
import math,random,json,subprocess,tempfile
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'flux'
    subprocess.run(['c++','-O3','-std=c++17',str(root/'flux.cpp'),'-o',exe],check=True)
    lines=iter(subprocess.check_output([exe],text=True).splitlines())
def assess(rows):
    initial=rows[0][1]
    total=[0.,0.,0.]
    errors=[0.]*4
    snapshots=[]
    for i,(t,E,L,R,S) in enumerate(rows):
        if i:
            for j in range(3):
                total[j]+=(rows[i][2+j]+rows[i-1][2+j])*.5*(t-rows[i-1][0])
        estimates=[initial+sum(total),initial+total[0]+total[1],initial+total[0]+total[2],initial]
        errors=[max(x,abs(y-E)/initial) for x,y in zip(errors,estimates)]
        if t in [0,2,5,6,8,10,12]:
            snapshots.append(dict(t=t,direct=E,recovered=estimates[0],integrals=list(total)))
    return dict(zip(['complete','no_side','no_right','no_flux'],errors),snapshots=snapshots)
results={}
for n in [16,32,64,128]:
    block=[]
    for run in range(4):
        rows=[]
        for i in range(24*n+1):
            m,r,*values=map(float,next(lines).split())
            assert m==n and r==run
            rows.append(values)
        block.append(rows)
    results[n]={name:assess(rows) for name,rows in zip(['gaussian','shell7','shell16','deformed'],block)}
    for k,x in results[n].items():
        print(n,k,*['%.6g'%x[y] for y in ('complete','no_side','no_right','no_flux')],x['snapshots'][-1])
    for j in [1,2]:
        delta=[abs(s[1]-t[1])/block[0][0][1] for s,t in zip(block[0],block[j])]
        results[n]['shell'+str(7 if j==1 else 16)].update(before_4=max(delta[:8*n+1]),max_difference=max(delta))
        power=[max(abs(a-b) for a,b in zip(s[2:],t[2:]))/block[0][0][1] for s,t in zip(block[0],block[j])]
        results[n]['shell'+str(7 if j==1 else 16)].update(max_power_before_4=max(power[:8*n+1]),max_power_difference=max(power))
assert next(lines,None) is None
for name in results[128]:
    assert results[128][name]['complete']<6e-5
    for n in (16,32,64):
        assert 3.8<results[n][name]['complete']/results[n*2][name]['complete']<4.2
assert results[128]['shell16']['max_power_difference']<1e-12
assert results[128]['shell7']['max_difference']>.5
def noisy(rows,dt,seed):
    # Gaussian per-channel errors with standard deviation 1% E_initial per time.
    rng=random.Random(seed)
    n=len(rows)-1
    E0=rows[0][1]
    weights=[.5]+[1.]*(n-1)+[.5]
    true_delta=(rows[-1][1]-E0)/E0
    clean=dt*sum(f*sum(x[2:]) for x,f in zip(rows,weights))/E0
    err=clean-true_delta
    # Sum of independent Gaussian errors per time and across time is Gaussian.
    sd=.01*dt*math.sqrt(3*(n-.5))
    sample=sorted(abs(err+sd*rng.gauss(0,1)) for _ in range(20000))
    return dict(dt=dt,clean_endpoint_bias=err,noise_sd=sd,rmse=math.hypot(sd,err),abs_p95=sample[18999],
                bias_all_channels_plus_0_001=err+.001*3*dt*n,
                with_initial_noise_1pct_rmse=math.sqrt(sd*sd+err*err+.0001))
noise=[noisy(block[1][::stride],stride/256,1024+stride) for stride in (4,8,16,32,64)]
print(noise)
(root/'results.json').write_text(json.dumps(dict(convergence=results,noise=noise),indent=2,allow_nan=False)+'\n')
