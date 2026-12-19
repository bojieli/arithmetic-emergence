#!/bin/sh
# Only stage source files locally. All numerical work runs in a unique cloudml directory.
set -eu
cd "$(dirname "$0")/../.."
job=$(ssh cloudml 'mktemp -d /tmp/r357-energy.XXXXXXXX')
case "$job" in /tmp/r357-energy.????????) ;; *) exit 1;; esac
echo "Cloud workspace $job"
tar -cf - round357/energy/cloud/order.sh round357/energy/cloud/launch_original.txt round357/energy/*.py round357/energy/*.cpp round357/energy/*.sh round357/energy/*.md round357/energy/*.sha256 round304/ward/*.py round344/full/graph.py round316/stencil/stencil.py round250/stress/core.py round250/stress/eig.py round352/disorder/run.cpp round352/disorder/blocks.py | ssh cloudml "cd $job && tar xf - 2>/dev/null"
ssh cloudml "cd $job && bash -s" <<'REMOTE'
set -eu
python3 - <<'PY'
from pathlib import Path
p=Path("round250/stress/eig.py")
s=p.read_text()
p.write_text(s[:s.index("lib=ct.CDLL")]+"""def solve(a,n,vectors=False):
 import numpy as np
 m=np.frombuffer(a,dtype=np.complex128).reshape((n,n),order="F")
 v,w=np.linalg.eigh(m,UPLO="U")
 return v.tolist(),w.T.tolist() if vectors else None
"""+s[s.index("def put("):])
PY
cd round357/energy
shasum -a 256 -c protocol.sha256
./simulate.sh
./shadow.sh
python3 -B score.py >score.txt
python3 -B late.py >late.txt
cp cloud/launch_original.txt .
sh cloud/order.sh >order.txt
shasum -a 256 *.txt > cloud.sha256
REMOTE
dest=round357/energy/$(basename "$job")
mkdir "$dest"
ssh cloudml "cd $job/round357/energy && tar cf - score.txt late.txt shadow.txt distribution.txt history.txt order.txt launch_linux.txt launch_reversed.txt cloud.sha256" | tar xf - -C "$dest"
echo "Aggregates in $dest"
