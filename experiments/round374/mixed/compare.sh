set -eu
d=$(ssh cloudml 'mktemp -d')
tar czf - t*.dat t*.json compare.py |ssh cloudml "cd $d; mkdir first second; tar xzf - 2>/dev/null"
for name in first second;do
 src=../../round373/pairbudget
 if test "$name" = second;then src=../../round373/pairsecond;fi
 (cd "$src"; tar czf - tmain_128*.dat tmain_160*.dat) |ssh cloudml "cd $d/$name; tar xzf - 2>/dev/null"
done
ssh cloudml "cd $d; OPENBLAS_NUM_THREADS=1 python3 compare.py" >comparison.txt
cat comparison.txt
