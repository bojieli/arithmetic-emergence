set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
python3 -B leading.py
python3 -B exact.py
python3 -B theorem.py
python3 -B score.py
if test "${FULL:-0}" = 1;then
 d=$(mktemp -d)
 trap 'rm -rf "$d"' EXIT
 cp *.py rules.json "$d/"
 cd "$d"
 export OPENBLAS_NUM_THREADS=1
 for i in sensor audit scramble score;do python3 -B "$i.py";done
fi
