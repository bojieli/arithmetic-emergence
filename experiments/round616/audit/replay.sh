#!/bin/sh
set -eu
uv run --with sympy --with numpy python audit.py >audit.txt
cat audit.txt
