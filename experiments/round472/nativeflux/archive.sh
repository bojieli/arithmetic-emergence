set -eu
ssh cloudml3 'cd /public-tools/r472; test "$(wc -l <run.log)" -eq 9; OPENBLAS_NUM_THREADS=1 python3 score.py' >long_results.txt
ssh cloudml3 'cd /public-tools/r472; OPENBLAS_NUM_THREADS=1 python3 phase.py' >long_phase.txt
ssh cloudml3 'cd /public-tools/r472; python3 compact.py; tar czf - r0*.npz d_fine*.bin' >long.tar.gz
tar tzf long.tar.gz
