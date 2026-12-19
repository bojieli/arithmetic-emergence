#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" - <<'PY'
from pathlib import Path
s=Path('charge.cpp').read_text().replace('project(S,back,true);','''project(S,back,true);translate(S,C);
  for(int i=0;i<L;i++){
    double q=fmin(1.,fmax(0.,(atof(argv[7])+8-i*h*.712768189823743)/16));
    double m=q*q*q*(10+q*(-15+6*q));
    for(int k=0;k<N;k++)back[k*L+i]=C[i]+m*(back[k*L+i]-C[i]);
  }''')
Path('loc.cpp').write_text(s)
s=Path('charged.py').read_text().replace("'./charge'","'./loc'").replace('str(code)]','str(code),sys.argv[5]]').replace("f'charge{code}_","f'loc{sys.argv[5]}_")
Path('loc.py').write_text(s)
PY
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type loc.cpp -o loc
pids=()
for d in 200 240 300;do
 for r in 80 120;do "$py" loc.py 1 .125 "$d" 1 "$r" & pids+=("$!");done
done
for id in "${pids[@]}"; do wait "$id";done
