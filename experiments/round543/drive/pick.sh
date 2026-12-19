set -eu
tar -cf - pick.py | mier-connect ssh cloudml 'set -eu; cd /public-tools/r543; tar -xf -; for mode in guard ratio; do grep "^11 " $mode.log; done;export OPENBLAS_NUM_THREADS=1; python3 pick.py >pick.log; cat pick.log; nohup python3 polar.py check >direct.log 2>&1 </dev/null & echo $!'
