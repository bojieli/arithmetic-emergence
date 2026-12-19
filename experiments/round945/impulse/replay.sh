set -eu
cd "$(dirname "$0")"
P=../../round408/clocks/.venv/bin/python
shasum -a256 -c freeze.sha256
for p in interim/*.txt;do
 test -f "$p" || continue
 test -f "${p#interim/}" || continue
 head -n 4278 "${p#interim/}" | cmp - "$p"
done
"$P" score.py >latest.log
"$P" forecast_check.py >forecast.log
../../round417/relational/.venv/bin/python -B intrinsic.py >intrinsic.log
(cd ../../round946/impulse;../../round408/clocks/.venv/bin/python compare.py >compare.txt)
"$P" scaling.py >scaling.log
