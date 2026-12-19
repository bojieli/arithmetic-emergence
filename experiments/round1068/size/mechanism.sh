set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
for tag in weak mixed pure;do
 for w in 60 120 200;do "$py" mechanism.py "$tag" 1 .0625 1000 "$w" & done
done
wait
