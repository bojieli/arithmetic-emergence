#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/canonical-check361.XXXXXXXX')
case "$d" in /tmp/canonical-check361.????????) ;; *) exit 1;; esac
COPYFILE_DISABLE=1 tar cf - *.py *.sh *.cpp *.md *.txt *.dat *.json *.sha256 | ssh cloudml "cd $d && tar xf - 2>/dev/null"
ssh cloudml "cd $d && sha256sum -c protocol.sha256 source.sha256 outputs.sha256 finite.sha256 finiteout.sha256 && OPENBLAS_NUM_THREADS=1 python3 -B verify.py" >verification.txt
cat verification.txt
