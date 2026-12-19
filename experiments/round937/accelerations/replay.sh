#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" score.py >score.txt
"$py" transfer.py >transfer.txt
"$py" trajectory.py >trajectory.txt
"$py" evaluate.py >evaluate.txt
"$py" validation.py >validation.txt
shasum -a 256 -c freeze.sha256
