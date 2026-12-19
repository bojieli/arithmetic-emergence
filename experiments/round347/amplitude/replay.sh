set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
python3 -B score.py
python3 -B super.py
if test "${FULL:-0}" = 1;then
 d=$(mktemp -d)
 trap 'rm -rf "$d"' EXIT
 cp *.py rules.json "$d/"
 cd "$d"
 export OPENBLAS_NUM_THREADS=1
 for i in amplitude verifyseries directtest refine finaltest score;do python3 -B "$i.py";done
fi
