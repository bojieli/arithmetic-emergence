set -eu
for spec in cloudml3:636 cloudml4:636;do
 host=${spec%:*};r=${spec#*:};dest=.
 scp -O analyse.py "$host:/public-tools/r$r/"
 mier-connect ssh "$host" -- "cd /public-tools/r$r;export PYTHONPATH=/public-tools/r488/py OPENBLAS_NUM_THREADS=1; python3 analyse.py *_.*.bin" >"$dest/$host.log"
 scp -O "$host:/public-tools/r$r/*.dat" "$host:/public-tools/r$r/*.txt" "$dest/"
done
