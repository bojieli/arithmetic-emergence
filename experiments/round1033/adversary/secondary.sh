set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
for label in free null;do
 for q in l p;do
   "$py" verify.py "$q" "$label" 1 .04 &
 done
done
wait
"$py" summarize.py > results.log
