"""Branch-free readout using only two measured complex endpoint pairs."""
import cmath,json,math,os,random,subprocess,tempfile
from pathlib import Path
base=Path(__file__).resolve().parent
rng=random.Random(3117)
cases=[]
def case(group,n1,n2,i,j,b,A,m,a0,phase,h=.125,dt=.01):
    args=[n1,n2,i+n1*b,j+n2*b,b,A,m,a0,phase,h,dt]
    cases.append((group,args))
for name,n1,n2,A,m in [('equal',1,1,.6,1),('massless',1,1,.6,0),('weak',1,1,.03,1),
                      ('target_double',2,1,.6,1),('reference_double',1,2,.6,1),('unknown_reference',1,1,.6,1)]:
    for i in range(12):
        j=(i*5+1)%7-3 if name=='unknown_reference' else 0
        case(name,n1,n2,i,j,rng.randint(-3,3),A,m,rng.uniform(-.5,.5),rng.uniform(-math.pi,math.pi))
for A in (0,.6):
    for h,dt in ((.25,.02),(.125,.01),(.0625,.005)):
        case('control',1,1,11,0,0,A,1,0,.2,h,dt)
for b in (-3,0,4):
    case('branch',1,2,8,1,b,.6,1,.24,.8)
rng.shuffle(cases)
def detector(pair,n1,n2):
    # No truth, vector potential, Wilson loop, or previous samples supplied.
    z,w=pair
    if min(abs(z),abs(w))==0: return 0j
    return (z/abs(z))**n2*(w.conjugate()/abs(w))**n1

def decode(measurement,n1,n2):
    x,y=[detector(p,n1,n2) for p in measurement]
    if x*y==0: return None,None
    phase=cmath.phase(x.conjugate()*y)
    return round(12*phase/math.tau)%12,phase

with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'evolve'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(base/'evolve.cpp'),'-o',str(exe)],check=True)
    stdin=''.join(' '.join(map(str,args))+'\n' for _,args in cases)
    lines=subprocess.check_output([str(exe)],input=stdin,text=True).splitlines()
assert len(lines)==len(cases)
keys='energy rel_energy_error rel_charge_error gauss_error phase_drift max_wilson min_target min_reference final_center_a'.split()
spatial=random.Random(2027)
def spatial_test(vals,n1,n2,truth):
    pairs=[]
    for j in range(12):
        pair=[]
        for s in (0,1):
            theta=spatial.uniform(-math.pi,math.pi)
            pair.append([complex(*vals[i:i+2])*cmath.exp(1j*n*theta)
                         for i,n in zip((9+8*j+4*s,11+8*j+4*s),(n1,n2))])
        pairs.append(pair)
    center=spread=0
    sigma=.001
    def noise(sd):
        return complex(spatial.gauss(0,sd),spatial.gauss(0,sd))
    for _ in range(256):
        avg=[[v+noise(sigma/math.sqrt(12)) for v in endpoint] for endpoint in pairs[0]]
        center+=decode(avg,n1,n2)[0]==truth
        total=0j
        for pair in pairs:
            values=[[v+noise(sigma) for v in ep] for ep in pair]
            weight=1/sum((q/max(abs(z),1e-40))**2 for ep in values for z,q in zip(ep,(n2,n1)))
            total+=weight*detector(values[0],n1,n2).conjugate()*detector(values[1],n1,n2)
        spread+=round(12*cmath.phase(total)/math.tau)%12==truth
    return dict(center=center,spread=spread)
rows=[]
for (name,args),line in zip(cases,lines):
    n1,n2,r1,r2,b,A,m,a0,phase,h,dt=args
    assert math.gcd(n1,n2)==1
    vals=list(map(float,line.split()))
    assert len(vals)==105 and all(math.isfinite(x) for x in vals)
    fields=[complex(*vals[i:i+2]) for i in range(9,17,2)]
    # Independent random gauge convention at either endpoint.
    measurement=[]
    for s in (0,1):
        theta=rng.uniform(-math.pi,math.pi)
        measurement.append([fields[2*s+i]*cmath.exp(1j*n*theta) for i,n in enumerate((n1,n2))])
    guess,phi=decode(measurement,n1,n2)
    noisy={}
    if A:
        for sigma in (1e-5,.001,.01):
            trials=[]
            for _ in range(256):
                y=[[v+complex(rng.gauss(0,sigma),rng.gauss(0,sigma)) for v in endpoint] for endpoint in measurement]
                trials.append(decode(y,n1,n2)[0])
            noisy[str(sigma)]=sum(g==(n2*r1-n1*r2)%12 for g in trials)
    truth=(n2*r1-n1*r2)%12
    err=abs(math.remainder(phi-math.tau*truth/12,math.tau)) if phi is not None else None
    rows.append(dict(group=name,n1=n1,n2=n2,r1=r1,r2=r2,branch=b,A=A,m=m,a0=a0,phase=phase,h=h,dt=dt,
                     array_test=spatial_test(vals,n1,n2,truth) if A else None,invariant=truth,guess=guess,error=err,final_target=abs(fields[0]),final_reference=abs(fields[1]),
                     noisy_correct=noisy,**dict(zip(keys,vals))))
summary={}
for name in sorted(set(x['group'] for x in rows)):
    group=[x for x in rows if x['group']==name and x['A']]
    summary[name]=dict(count=len(group),array_accuracy={key:sum(x['array_test'][key] for x in group)/(256*len(group)) for key in ('center','spread')},different_labels=len(set(x['guess'] for x in group)),
                       min_final_reference=min(x['final_reference'] for x in group),max_error=max(x['error'] for x in group),
                       max_energy_error=max(x['rel_energy_error'] for x in group),
                       noisy_fraction={k:sum(x['noisy_correct'][k] for x in group)/(256*len(group)) for k in group[0]['noisy_correct']})
    print(name,summary[name])
assert all((x['guess']==x['invariant'] if x['A'] else x['guess'] is None) for x in rows)
assert summary['reference_double']['different_labels']==6
assert max(x['rel_charge_error'] for x in rows)<1e-11
assert max(x['gauss_error'] for x in rows)<1e-10
(base/'results.json').write_text(json.dumps(dict(summary=summary,runs=rows),indent=2)+'\n')
