#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/paired362.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - nonlinear.cpp nonlinear.md |ssh cloudml "cd $d && tar xf -"
ssh cloudml "cd $d && sha256sum nonlinear.cpp nonlinear.md >pair.sha256 && g++ -march=native -O3 nonlinear.cpp -o test && bash -c 'for f in 01234 01324;do for e in .01 .001 .000002;do for n in 64 128;do for l in 20 35;do echo \$l \$n \$e \$f;done;done;done;done' | xargs -P8 -n4 ./test >pairs.txt && tar cf - pair.sha256 pairs.txt" |tar xf -
COPYFILE_DISABLE=1 tar cf - pairscore.py scan.npy |ssh cloudml "cd $d && tar xf - && OPENBLAS_NUM_THREADS=1 python3 pairscore.py" > pairscore.txt
