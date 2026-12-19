set -eu
tar -cf - archive.py read.py | mier-connect ssh cloudml 'cd /public-tools/r497; tar -xf -'
for style in "$@";do
 mier-connect ssh cloudml "cd /public-tools/r497; export OPENBLAS_NUM_THREADS=1; python3 archive.py $style; python3 read.py '${style}_*.npz' >$style.csv; tar -cf - $style.csv $style-traces.npz" |tar -xf -
done
