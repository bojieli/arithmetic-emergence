set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
mkdir -p fine
sed 's/predict(scale,tag,width/predict(scale,"fine\/"+tag,width/' run.py > grid.py
"$py" grid.py mixed .5 .0625 2000 240 2
cd fine
../../../round417/relational/.venv/bin/python -c "import sys;sys.path.insert(0,'..');from scores import evaluate; evaluate('mixed',240,2)" >fine.log
