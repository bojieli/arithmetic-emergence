from run import *
import subprocess,tempfile
def forecast(n):
 verify('mechanism')
 verify('energy')
 data=json.loads(Path('energy_predictions.json').read_bytes())
 energy={}
 with open('energy.txt') as f:
  for line in f:
   v=line.split()
   energy.setdefault(tuple(map(float,v[:7])),[]).append(float(v[16]))
 out=[]
 cases=[]
 for p in data:
  cfg=tuple(p['cfg'])
  m,s,d,L,T,v,e=cfg
  z=int(v//10==1)
  velocity=p['velocity']
  c2=1+.01/s**2
  tau=list(accumulate([.4*math.sqrt(1-w*w/c2) for w in velocity],initial=0.))
  rho=sum(energy[cfg])/sum(energy[m,s,d,L,T,v//10*10,e])*math.sqrt(1-(sum(velocity)/len(velocity))**2/c2)
  A=1.
  for _ in range(10):
   A-=(A*A*(1.2-.2*math.log(A))-1.2*rho)/(A*(2.2-.4*math.log(A)))
  for a,r in [(1,1),(A,rho)]:cases.append(' '.join(map(str,[n,z,a,r]+tau)))
  out.append(dict(cfg=cfg,rho=rho,A=A,baseline=[fit(y) for y in p['proper']]))
 with tempfile.TemporaryDirectory() as tmp:
  exe=str(Path(tmp)/'osc')
  subprocess.run(['c++','-O3','-ffp-contract=off','-std=c++17','predict.cpp','-o',exe],check=True)
  rows=iter(subprocess.check_output([exe],input='\n'.join(cases),text=True).splitlines())
 for q in out:
  obs=[]
  for _ in range(2):
   v=[list(map(float,next(rows).split())) for j in range(601)]
   obs.append([fit(phase([z[k] for z in v])) for k in [0,1]])
  q['pred']=[b*y/x for b,x,y in zip(q['baseline'],*obs)]
 return (json.dumps(out,indent=2)+'\n').encode()
if __name__=='__main__':
 for n in [512,1024]:
  data=forecast(n)
  name=f'model{n}.json'
  with open(name,'xb') as f:f.write(data)
  digest=hashlib.sha256(data).hexdigest()
  Path(f'model{n}.sha256').write_text(digest+'  '+name+'\n')
  print(n,digest)
