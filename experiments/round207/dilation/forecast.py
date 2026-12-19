from pathlib import Path
import json,subprocess,tempfile
p=json.loads(Path('original.json').read_text())['params']
out=[]
with tempfile.TemporaryDirectory() as path:
 cmd=path+'/fourier'
 subprocess.run(['c++','-std=c++17','-O3','fourier.cpp','-o',cmd],check=True)
 for n,g in [(40,1024),(64,1024),(96,1024),(96,2048)]:
  pars=[n,g,p['alpha'],p['beta'],p['rho'],p['W'],p['mu1'],2*p['emission'][1][0]/p['W']]
  rows=subprocess.check_output([cmd],input=' '.join(map(str,pars))+'\n',text=True)
  out.append([dict(index=int(i),d=int(d),full=float(f),blend=float(b),D=float(t)) for i,d,f,b,t in [line.split() for line in rows.splitlines()]])
print([max(abs((a[k]-b[k])/out[-1][i%4][k]) for i,(a,b) in enumerate(zip(x,y)) for k in ('full','blend')) for x,y in zip(out,out[1:])])
Path('limit.json').write_text(json.dumps(out,indent=2)+'\n')
