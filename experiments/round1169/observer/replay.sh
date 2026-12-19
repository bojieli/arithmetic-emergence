set -eu
P=../../round408/clocks/.venv/bin/python
for f in freeze.sha256 blind.sha256 precision.sha256 inputs.sha256; do shasum -a 256 -c "$f";done
for f in test blind precision bound;do "$P" "$f.py" >"$f.log";done
