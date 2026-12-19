#!/bin/sh
set -eu
for script in chain groups decode
do
  uv run --with python-flint --with sympy --with numpy python "$script.py" >"$script.txt"
  cat "$script.txt"
done
