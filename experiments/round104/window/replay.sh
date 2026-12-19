set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c diagnostics.sha256
python3 run.py
python3 diagnostics.py
python3 bound.py
shasum -a 256 -c precision.sha256
python3 precision.py
python3 gradient.py
python3 cutoffs.py
