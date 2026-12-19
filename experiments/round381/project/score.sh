set -eu
cd "$(dirname "$0")"
ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat host1) $(cat host2) $(cat ../../round379/relax/host1) $(cat ../../round379/relax/host2)" <score.py >snapshot.tmp
mv snapshot.tmp snapshot.txt
cat snapshot.txt
