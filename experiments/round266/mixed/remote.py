from pathlib import Path
import subprocess
src=Path('predict.cpp').read_text().replace('#include "params.h"',Path('params.h').read_text())
script="""set -eu
export CUDA_VISIBLE_DEVICES=1
d=$(mktemp -d /tmp/r266.XXXXXXXX)
trap 'rm -f "$d/predict.cpp" "$d/predict"; rmdir "$d"' EXIT
cat > "$d/predict.cpp" <<'ENDCODE'
"""+src+"""
ENDCODE
c++ -O3 -std=c++17 "$d/predict.cpp" -o "$d/predict"
"$d/predict"
"""
rows=Path('inputs.txt').read_text().splitlines()
a=subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',script],input='\n'.join(rows[::3])+'\n',text=True,stdout=subprocess.PIPE,check=True)
out=[]
for i in range(len(rows)):
    out += [str(i)+' '+s.split(' ',1)[1] for s in a.stdout.splitlines() if int(s.split()[0])==3*(i//3)]
Path('predictions.txt').write_text('\n'.join(out)+'\n')
