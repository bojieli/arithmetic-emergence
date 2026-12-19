set -eu
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c method.sha256
shasum -a 256 -c alias.sha256
"$py" predict.py >prediction.txt
"$py" alias.py >>prediction.txt
shasum -a 256 prediction.txt ../compact/blind.npz >forecast.sha256
cat forecast.sha256
grep -e '^primary' -e '^alias' prediction.txt
