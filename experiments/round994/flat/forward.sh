#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B - <<'PY'
from pathlib import Path
s=Path('../../round984/stretch/wave.cpp').read_text()
s=s.replace('V u(N*L)','V C((T+L+1)*16),H(C.size());for(auto a:{&C,&H})if(fread(a->data(),8,C.size(),stdin)!=C.size())return 3; V u(N*L)')
s=s[:s.index('        edge(t-delay')]+'''        B[0]=i?(H[n+16*i]-H[max(0,n-16*i)])/(2*i):C[n];
'''+s[s.index('        for(int k=0;k<count;k++)p[k].inc'):]
Path('forward.cpp').write_text(s)
PY
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type forward.cpp -o forward
pids=()
for q in l m p;do "$P" -B forward.py "$q" & pids+=("$!");done
for id in "${pids[@]}";do wait "$id";done
