from theory import *
import subprocess
def jobs():
 out=[]
 for n in (1,4,16,32):
  for law in (0,1):
   z=setup(n,law)[0][-1]
   for T in (64,128,256):
    for gamma in ([g,-g,0.] if n==32 else [g,-g]):
     for sign in (1,-1):out.append([n,law,T,gamma,sign*amp(T),z.real,z.imag])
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
