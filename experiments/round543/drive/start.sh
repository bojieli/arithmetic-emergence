set -eu
tar -cf - basis.py polar.py protocol.md | mier-connect ssh cloudml 'set -eu; mkdir -p /public-tools/r543/raw; cd /public-tools/r543; tar -xf -; cp ../r519/grid ../r519/cal.py ../r519/native_*.npz .; export TMPDIR=$PWD; test ! -e polar.log; nohup env OPENBLAS_NUM_THREADS=1 python3 polar.py >polar.log 2>&1 </dev/null & echo $!'
