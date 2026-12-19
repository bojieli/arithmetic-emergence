from coefficient import *
from statistics import median
import tempfile,subprocess
c=coefficient(True,tau/40)
amplitudes=[1,10,20,25,35,40,50,60,70,80,100]
waves=[0,.05,.10,.15,.20,.30]
data=[' '.join(map(str,[a,k,*c['previous'],*c['cell']])) for a in amplitudes for k in waves]
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'sim'
    subprocess.run(['c++','-O3','-std=c++17','-ffp-contract=off','side.cc','-o',exe],check=True)
    raw=subprocess.check_output([exe],text=True,input='\n'.join(data)+'\n')
allrows={}
for s in raw.splitlines():
    a,k,t,w,fd=s.split()
    key=int(a),float(k)
    row=allrows.setdefault(key,dict(gain=[],check=[]))
    assert len(row['gain'])*8==int(t)
    row['gain'].append(float(w));row['check'].append(float(fd))

f={int(k):v for k,v in json.loads(Path('shifts.json').read_text()).items()}
f[0]=0.
def secant(a):
    lo=max(k for k in f if k<a);hi=min(k for k in f if k>a)
    return (f[hi]-f[lo])/(hi**2-lo**2)
def pred(a,k,g,t):
    D=c['curvature'][0]*k*k/2
    E=D+2*g*a*a
    l=cmath.sqrt(D*E)
    x=cmath.cos(l*t);y=-E*cmath.sin(l*t)/l if l else -E*t
    return hypot(abs(x),abs(y))
rows=[]
for (a,k),r in allrows.items():
    y=r['gain']
    assert len(y)==513 and all(isfinite(t) for t in y)
    z=dict(a=a,k=k,value=y[256],late=y[-1],maximum=max(y),minimum=min(y),secant=secant(a))
    for name,g in [('weak',c['g']),('slope',secant(a))]:
        p=pred(a,k,g,409.6)
        z[name]=p;z[name+'_err']=abs(log(p/y[256]))
    if r['check'][0]:
        z['finite']=r['check'][256];z['finite_late']=r['check'][-1]
    rows.append(z)
for a in amplitudes:
    v=[x for x in rows if x['a']==a]
    print(a, ['%.4g'%x['value'] for x in v], ['%.4g'%x['late'] for x in v])
for key in ('weak','slope'):print(key,median(x[key+'_err'] for x in rows if x['a']>=50))
print('weak max',max(abs(x['weak']/x['value']-1) for x in rows if x['a']<=10))
print('finite',[x for x in rows if 'finite' in x])
Path('results.json').write_text(json.dumps(rows,indent=1,allow_nan=False)+'\n')
