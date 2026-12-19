from theory import *
import subprocess
def jobs():
 out=[]
 for x in json.loads(Path('predictions.json').read_text())['check']:
  if x['T']!=8:continue
  for law in (0,1):
   for amp in ([.001,.0005] if x['m']==2 and law==0 else [.001]):
    out.append([x['r'],x['m'],law,amp,*x['za'],x['zb'],*x['v']])
 return out
if __name__=='__main__':
 subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
 subprocess.run(['shasum','-a','256','-c','forecast.sha256'],check=True)
 args=jobs();text=' '.join(map(str,fp+[len(args)]))+'\n'+'\n'.join(' '.join(map(str,y)) for y in args)+'\n'
 script='''set -eu
d=$(mktemp -d)
trap 'rm -f "$d/check.cpp" "$d/program"; rmdir "$d"' EXIT
cat >"$d/check.cpp" <<'CODE'
'''+Path('direct.cpp').read_text()+'''
CODE
g++ -std=c++17 -O3 -fopenmp "$d/check.cpp" -o "$d/program"
OMP_NUM_THREADS=8 "$d/program"
'''
 Path('input.txt').write_text(text)
 Path('observations.txt').write_text(subprocess.check_output(['ssh','-T','cloudml',script],input=text,text=True))
