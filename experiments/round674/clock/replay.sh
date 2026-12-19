set -eu
py=${PYTHON:-../../round417/relational/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1
for f in ratios crossing paired radar reference stress retest
do
 case $f in
 ratios) out=single;;
 crossing) out=cross;;
 paired) out=pair;;
 *) out=$f;;
 esac
 "$py" "$f.py" > "$out.txt"
done
"$py" verify.py
