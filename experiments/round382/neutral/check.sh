set -eu
cd "$(dirname "$0")"
ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat ../../round381/project/host1) $(cat ../../round381/project/host2)" <calc.py >results.txt
cat results.txt
ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat ../../round381/project/host1) $(cat ../../round381/project/host2) $(cat ../../round379/relax/host1) $(cat ../../round379/relax/host2)" <cost.py >cost.txt
cat cost.txt
