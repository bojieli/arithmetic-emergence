from pathlib import Path
import json,subprocess,tempfile
cell=json.loads(Path('cell.json').read_text())
d=cell['rows'][0]
tests=[]
for N in [1,.01]:
 for beta in [0,d['beta']]:
  for h in [.04,.02,.01]:
   for cut in [18,24]:
    tests.append([d['Kx'],d['a'],cell['b'],d['q'],beta,N,-12,cut,round((cut+12)/h)])
 for cut in [12,18,24]:
  tests.append([d['Kx'],d['a'],0,d['q'],0,N,-12,cut,round((cut+12)/.01)])
with tempfile.TemporaryDirectory() as t:
 exe=Path(t)/'gauss'
 subprocess.run(['c++','-std=c++17','-O3','radial.cpp','-o',exe],check=True)
 data=subprocess.check_output([exe],input=''.join(' '.join(map(str,k))+'\n' for k in tests),text=True)
out=[]
for vals,line in zip(tests,data.splitlines(),strict=True):
 par=dict(zip('K a b q beta N lo hi n'.split(),vals))
 obs=dict(zip('R E T grad quartic mixed drive peak tail virial residual curvature flux fd005 fd002 fd001'.split(),map(float,line.split()),strict=True))
 ratio=obs['curvature']/obs['T']
 if par['b']:
  assert ratio>8/3 and obs['E']<0 and abs(obs['virial']/obs['T'])<1e-7
 out.append(dict(parameters=par,obs=obs))
 if par['n']>2500 or par['b']==0:print(par['N'],par['beta'],par['b'],par['hi'],'R %.6g E %.8g T %.8g peak %.6g tail %.6g flux %.9g curv %.6g relative %.4g'%(obs['R'],obs['E'],obs['T'],obs['peak'],obs['tail'],obs['flux'],ratio,obs['fd001']/obs['curvature']-1))
Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
