set -eu
cat mixed.py|ssh cloudml3 'mkdir -p /public-tools/r486; cd /public-tools/r486; cat >mixed.py; export OPENBLAS_NUM_THREADS=1; for w in .414 .412 .407 .394591845; do python3 mixed.py $w 1 400 3 0 >a$w.log & done; wait'
