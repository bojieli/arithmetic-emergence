set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
for s in fit audit compare returnwave; do
  out=$s
  if [ "$s" = fit ]; then out=data; fi
  "$py" "$s.py" >"$out.txt"
done
