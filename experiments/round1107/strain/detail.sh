#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for r in r1103 r1107;do
 COPYFILE_DISABLE=1 tar cf - envelope.py | mier-connect ssh cloudml2 -- "set -eu;cd /tmp/$r;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;if [ -e more ]; then python3 envelope.py follow more >&2;else python3 envelope.py plan >&2;fi;tar cf - compact/*-shape.npz"|tar xf -
done
