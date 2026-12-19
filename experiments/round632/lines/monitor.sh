set -eu
for spec in cloudml3:632 cloudml4:632 cloudml3:633;do
 host=${spec%:*};r=${spec#*:};dest=../..//round$r
 if test "$r" = 633;then dest=$dest/positive;else dest=$dest/lines;fi
 scp -O analyse.py "$host:/public-tools/r$r/"
 mier-connect ssh "$host" -- "cd /public-tools/r$r;export PYTHONPATH=/public-tools/r488/py OPENBLAS_NUM_THREADS=1; python3 analyse.py *_.05.bin" >"$dest/$host.log"
 scp -O "$host:/public-tools/r$r/*.dat" "$host:/public-tools/r$r/*.txt" "$dest/"
done
