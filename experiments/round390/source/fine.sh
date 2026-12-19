set -eu
cd "$(dirname "$0")"
d=$(cat arithhost)
sed 's/for dt in \[.125,.0625\]/for dt in [.03125,.015625]/' dynamic.py|ssh cloudml "cd $d;cat >fine.py"
ssh cloudml "cd $d;export OPENBLAS_NUM_THREADS=1;for n in \$(seq 4 31);do nohup python3 fine.py \$n >f\$n.log 2>&1 </dev/null & done"
