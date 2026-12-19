set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
mkdir -p checks
sed 's/predict(scale,tag,width/predict(scale,"checks\/"+tag,width/' run.py > test.py
for tag in weak mixed pure;do
 "$py" test.py "$tag" 1 .04 2000 240 2 &
done
wait
cd checks
../../../round417/relational/.venv/bin/python ../scores.py 240 >control.log
