set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
PY=${PY:-../../round408/clocks/.venv/bin/python}
shasum -a 256 -c freeze.sha256
"$PY" finite.py > finite.log
"$PY" dirac.py > dirac.log
"$PY" optimal.py > optimal.log
"$PY" packets.py > packets.log
"$PY" focus.py > focus.log
uv run --offline --python 3.13 --with python-flint==0.9.0 python certify.py > certificate.log
