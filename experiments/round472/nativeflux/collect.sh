set -eu
ssh cloudml3 'cd /public-tools/r472; while kill -0 135159 2>/dev/null || kill -0 137553 2>/dev/null || kill -0 133116 2>/dev/null; do sleep 6; done; test "$(wc -l <thick.log)" -eq 4 && OPENBLAS_NUM_THREADS=1 python3 summary.py' >all_results.txt
for task in all_phase partial; do ssh cloudml3 "cd /public-tools/r472; OPENBLAS_NUM_THREADS=1 python3 $task.py" >$task.txt; done
ssh cloudml3 'cd /public-tools/r472; python3 save.py && tar czf - f0*.npz t0*.npz fine.log thick.log' >extension.tar.gz
tar tzf extension.tar.gz
