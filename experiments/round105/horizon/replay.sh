set -eu
for name in protocol gate near;do shasum -a 256 -c "$name.sha256"; done
python3 bound.py
python3 run.py
python3 gate.py
