from verify import *
import clockredact
for path in ['fraction.sha256','fractionforecast.sha256']:
 for line in open(path):
    digest,name=line.split()
    assert digest==h(name)
assert h('clock.json')==Path('clockcommitment.txt').read_text().strip()
raw=np.load('fraction.npz')['raw']
err=np.max(abs(clockredact.assemble(Path('data'))-raw))
print('fraction replay',err);assert err<1e-14
obs=json.load(open('clock.json'))['cases']
with open('fraction_scores.csv','w') as f:
 out=csv.writer(f);out.writerow('mode case T step D gain L R Y correction dT dStepPPM dD dGain errorL errorR dY dCorrection pass'.split())
 for line in open('fractionforecast.txt'):
    if line.startswith('ranks'):continue
    mode,i,q,a,b,bias,v,st,gn,step=line.split()
    i=int(i);z=obs[i]
    e=[float(st)-z['start'],1e6*(float(step)-z['step']),float(q)-D[i],float(gn)-z['gain'],abs(complex(a)-L[i]),abs(complex(b)-R[i]),float(v)-y[i],float(bias)-y[i]+c[i]]
    passed=int(np.all(abs(np.array(e))<np.array([.01,20,1,.02,.02,.02,.025,.025])))
    out.writerow([mode,i,z['start'],z['step'],D[i],z['gain'],L[i],R[i],y[i],y[i]-c[i],*e,passed])
    print(mode,i,*e,passed)
