set -eu
d=$(ssh cloudml 'mktemp -d')
tar czf - front.py tmain*.dat -C ../pairbudget tmain_160_0.json |ssh cloudml "cd $d; tar xzf - 2>/dev/null"
ssh cloudml "cd $d; cat >energy.dat; OPENBLAS_NUM_THREADS=1 python3 front.py" <../pairbudget/tmain_160_0.dat >front.txt
ssh cloudml "cat $d/pair.svg" >../../round371/article/art/pair.svg
cat front.txt
