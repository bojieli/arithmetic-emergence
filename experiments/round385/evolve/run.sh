set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/evolve385.XXXXXXXX')
echo "$d">host
COPYFILE_DISABLE=1 tar cf - evolve.py -C ../../round384/boost test.py |ssh cloudml "cd $d && tar xf - 2>/dev/null"
ssh cloudml "cd $d; export OPENBLAS_NUM_THREADS=1; for r in 8 16 32;do for c in 0 1;do for dt in .125 .0625; do nohup python3 evolve.py \$r \$c \$dt 18 >run_\${r}_\${c}_\$dt.txt 2>&1 </dev/null & done; done;done; nohup python3 evolve.py 8 0 .0625 26 >large.txt 2>&1 </dev/null &"
