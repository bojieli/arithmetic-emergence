set -eu
tar -cf - model.py search.py | mier-connect ssh cloudml 'set -eu; cd /public-tools/r543; tar -xf -; test "$(wc -l <polar.log)" = 264; export OPENBLAS_NUM_THREADS=1; python3 model.py; nohup python3 search.py >search.log 2>&1 </dev/null & echo $!'
