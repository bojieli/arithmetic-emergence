set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
shasum -a256 -c freeze.sha256
"$py" calibrate.py
"$py" evaluate.py
