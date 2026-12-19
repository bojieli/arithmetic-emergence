from pathlib import Path
import sys,subprocess
subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
for i in list(map(int,sys.argv[1:])) or [-1,0,1,2,3]:
 path=Path(f'energy{i}.json')
 if path.exists():continue
 cmd='''set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
d=$(mktemp -d)
trap 'rm -f "$d/energy.py"; rmdir "$d"' EXIT
cat >"$d/energy.py" <<'CODE'
'''+Path('energy.py').read_text()+f'''
CODE
python3 "$d/energy.py" {i}
'''
 temp=path.with_suffix('.part')
 with temp.open('wb') as dst,path.with_suffix('.log').open('w') as log:
  subprocess.run(['ssh','-T','cloudml',cmd],input=Path('design.json').read_bytes(),stdout=dst,stderr=log,check=True)
 temp.rename(path)
 print(i,flush=True)
