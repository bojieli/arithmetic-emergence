set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
shasum -c freeze.sha256
"$py" compare.py > latest.txt
if [ "${1:-}" = full ];then
  "$py" model.py > repeat.txt
  diff forecast.txt repeat.txt
  for s in sensitivity audit extended paths;do
    "$py" "$s.py" > "$s.txt"
  done
fi
