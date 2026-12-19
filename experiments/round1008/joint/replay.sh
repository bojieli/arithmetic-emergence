set -eu
cd "$(dirname "$0")"
P=../../round417/relational/.venv/bin/python
shasum -a256 -c archived.sha256
shasum -a256 -c extra.sha256
shasum -a256 -c compact.sha256
"$P" validate.py
"$P" test.py .0625 .04
"$P" scale.py
