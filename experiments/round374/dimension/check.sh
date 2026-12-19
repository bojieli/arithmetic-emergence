set -eu
d=$(ssh cloudml 'mktemp -d')
(cd ../../round373; tar czf - pairsecond/tmain*dat pairbudget/tmain*dat imagecheck/twide*dat holdout/tholdout*dat -C ../round374/dimension score.py) |ssh cloudml "cd $d; tar xzf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 score.py" >results.txt
cat results.txt
