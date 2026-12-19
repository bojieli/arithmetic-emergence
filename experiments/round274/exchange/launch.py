from theory import *
import subprocess,tempfile
def jobs():
 rows=json.loads(Path('predictions.json').read_text())
 out=[]
 for i,z in enumerate(rows):
  if z['n']>(1 if z['r'] else 8):continue
  v=eig(z['r'],0.)[1] if z['r'] else [1.]*5
  for a in (.001,.0005):
   for j,(p,q) in enumerate([(z['p'],z['q']),(z['q'],z['p'])]):
    out.append((i,j,[z['n'],z['law'],z['r'],*p,*q,a,*v]))
 return out
if __name__=='__main__':
 for h in ('prospective.sha256','forecast.sha256'):subprocess.run(['shasum','-a','256','-c',h],check=True)
 args=jobs();text=str(len(args))+'\n'+'\n'.join(' '.join(map(str,y)) for i,j,y in args)+'\n'
 Path('input.txt').write_text(text)
 with tempfile.TemporaryDirectory() as d:
  subprocess.run(['c++','-std=c++17','-O3','direct.cpp','-o',d+'/direct'],check=True)
  Path('observations.txt').write_text(subprocess.check_output([d+'/direct'],input=text,text=True))
