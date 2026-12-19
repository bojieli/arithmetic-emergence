set -eu
ssh cloudml3 'cd /public-tools/r486; export OPENBLAS_NUM_THREADS=1; for w in .414 .412 .407 .394591845; do python3 mixed.py $w .5 500 4 0 >f$w.log & done; wait'
