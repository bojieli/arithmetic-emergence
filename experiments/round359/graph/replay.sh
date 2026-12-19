#!/bin/sh
set -eu
cd "$(dirname "$0")"
job=$(ssh cloudml 'mktemp -d /tmp/r359-graph.XXXXXXXX')
case "$job" in /tmp/r359-graph.????????) ;; *) exit 1;; esac
echo "Cloud workspace $job"
tar -cf - *.py *.cpp *.sh *.md *.sha256 | ssh cloudml "cd $job && tar xf - 2>/dev/null"
ssh cloudml "cd $job && bash -s" <<'REMOTE'
set -eu
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum -c protocol.sha256
bash simulate.sh
bash large.sh
bash occupied.sh
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range verify.cpp -o verify
./verify > verify.txt
python3 -B score.py >score.txt
sha256sum -c outputs.sha256
REMOTE
