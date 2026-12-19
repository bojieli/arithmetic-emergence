set -eu
if [ "$1" = 260 ];then out=.; else out=far;fi
sh fetch.sh "$1"
sha256sum -c neutral.sha256
../../round417/relational/.venv/bin/python neutral.py "$1" >"$out/neutral.txt"
cat "$out/summary.txt" "$out/neutral.txt"
../../round417/relational/.venv/bin/python phases.py "$1" >"$out/phases.txt"
