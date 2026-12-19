from theory import *
import subprocess
def jobs():
 out=[]
 for r in (1,2):
  for m in (2,4):
   for law in (0,1):
    p=parameters(1,r,20,2*pi*m/20,law)
    for amp in (.001,.0005):
     out.append([r,m,law,amp,p['za'].real,p['za'].imag,p['zb'],*p['v']])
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
