set -eu
uv run --offline --with python-flint --with sympy --with numpy python certify.py >results.log
