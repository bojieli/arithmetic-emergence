from theory import *
import subprocess,tempfile
def jobs():
 return [[x['r'],x['m'],x['law'],amp,*x['za'],*x['zb'],*eig(x['r'],0.)[1]] for x in json.loads(Path('predictions.json').read_text())['check'] if x['T']==8 for amp in (.001,.0005)]
if __name__=='__main__':
 for h in ('prospective.sha256','forecast.sha256'):subprocess.run(['shasum','-a','256','-c',h],check=True)
 args=jobs();text=' '.join(map(str,fp+[len(args)]))+'\n'+'\n'.join(' '.join(map(str,y)) for y in args)+'\n'
 Path('input.txt').write_text(text)
 with tempfile.TemporaryDirectory() as d:
  subprocess.run(['c++','-std=c++17','-O3','direct.cpp','-o',d+'/direct'],check=True)
  Path('observations.txt').write_text(subprocess.check_output([d+'/direct'],input=text,text=True))
