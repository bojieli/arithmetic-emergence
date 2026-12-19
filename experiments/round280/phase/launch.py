from theory import *
import subprocess
def jobs():
 out=[]
 for n in (8,16,32):
  for L in (4,10):
   z=setup(n,L)[0][-1]
   for T in (80,160):
    for gamma in (.016,-.016,.048,-.048):
     for sign in (1,-1):out.append([n,0,T,L,gamma,sign*amp(T,L),z.real,z.imag])
 return out
if __name__=='__main__':
 for h in ('prospective.sha256','forecast.sha256'):subprocess.run(['shasum','-a','256','-c',h],check=True)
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
