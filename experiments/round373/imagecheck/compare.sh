set -eu
d=$(ssh cloudml 'mktemp -d')
cd ..
tar czf - imagecheck/compare.py imagecheck/twide*dat pairbudget/tmain*dat holdout/tholdout*dat |ssh cloudml "cd $d; tar xzf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 imagecheck/compare.py" >imagecheck/compare.txt
cat imagecheck/compare.txt
