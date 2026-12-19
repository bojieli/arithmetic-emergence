set -eu
tar -cf - weight.py protocol.md | mier-connect ssh cloudml 'set -eu; cd /public-tools/r543; tar -xf -; cp selected.txt plain.txt; for mode in guard ratio; do nohup env OPENBLAS_NUM_THREADS=1 python3 weight.py $mode >$mode.log 2>&1 </dev/null & echo $!;done'
